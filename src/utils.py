import pandas as pd
import matplotlib.pyplot as plt

# Outlier analysis and handling functions
def detect_outliers_iqr(data, column, multiplier=1.5):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - multiplier * IQR
    upper_bound = Q3 + multiplier * IQR
    
    outliers_mask = (data[column] < lower_bound) | (data[column] > upper_bound)
    n_outliers = outliers_mask.sum()
    pct_outliers = (n_outliers / len(data)) * 100
    
    return {
        'Q1': Q1,
        'Q3': Q3,
        'IQR': IQR,
        'lower_bound': lower_bound,
        'upper_bound': upper_bound,
        'outliers_mask': outliers_mask,
        'n_outliers': n_outliers,
        'pct_outliers': pct_outliers
    }
    
def print_outlier_summary(outlier_info, column_name):
    print(f"Analysis Outliers for '{column_name}' (IQR Method)")
    print(f"Q1 (25th percentile):        {outlier_info['Q1']:>12.2f}")
    print(f"Q3 (75th percentile):        {outlier_info['Q3']:>12.2f}")
    print(f"IQR (Q3 - Q1):               {outlier_info['IQR']:>12.2f}")
    print()
    print(f"Lower bound (Q1 - 1.5*IQR):  {outlier_info['lower_bound']:>12.2f}")
    print(f"Upper bound (Q3 + 1.5*IQR):  {outlier_info['upper_bound']:>12.2f}")
    print()
    print(f"Amount of outliers:           {outlier_info['n_outliers']:>12,}")
    print(f"Percentage outliers:          {outlier_info['pct_outliers']:>11.2f}%")
    print("-" * 70)
    
def cap_outliers_iqr(data, column, multiplier=1.5, inplace=False):
    outlier_info = detect_outliers_iqr(data, column, multiplier)
    
    if not inplace:
        data = data.copy()
    
    n_capped = ((data[column] < outlier_info['lower_bound']) | 
                (data[column] > outlier_info['upper_bound'])).sum()
    
    data[column] = data[column].clip(
        lower=outlier_info['lower_bound'],
        upper=outlier_info['upper_bound']
    )
    
    result_info = {
        'n_capped': n_capped,
        'lower_bound': outlier_info['lower_bound'],
        'upper_bound': outlier_info['upper_bound'],
        'new_min': data[column].min(),
        'new_max': data[column].max()
    }
    
    if inplace:
        return result_info
    else:
        return data, result_info
    

# Derived variable creation functions    
def create_lead_time_bins(data, column='lead_time',
                         bins=None, labels=None, inplace=False):

    # Default bins and labels
    if bins is None:
        bins = [0, 7, 30, 90, 180, float('inf')]

    if labels is None:
        labels = [
            'Last-minute (0-7d)',
            'Short-term (8-30d)',
            'Medium-term (31-90d)',
            'Long-term (91-180d)',
            'Very long-term (181+d)'
        ]

    # Create bins
    binned_column = pd.cut(
        data[column],
        bins=bins,
        labels=labels,
        include_lowest=True
    )

    # Calculate distribution
    bin_counts = binned_column.value_counts().sort_index()
    bin_percentages = (binned_column.value_counts(normalize=True).sort_index() * 100)

    result_info = {
        'bin_edges': bins,
        'bin_labels': labels,
        'n_bins': len(labels),
        'distribution': bin_counts.to_dict(),
        'percentages': bin_percentages.to_dict(),
        'empty_bins': [label for label in labels if label not in bin_counts.index]
    }

    if inplace:
        data[f'{column}_bins'] = binned_column
        return result_info
    else:
        return binned_column, result_info


def create_binary_flag(data, column, threshold=None,
                      flag_name=None, strategy='median', inplace=False):
    # Determine threshold
    if threshold is None:
        if strategy == 'median':
            threshold = data[column].median()
        elif strategy == 'mean':
            threshold = data[column].mean()
        elif strategy.startswith('percentile_'):
            pct = int(strategy.split('_')[1])
            threshold = data[column].quantile(pct / 100)
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

    # Create binary flag
    binary_flag = (data[column] > threshold).astype(int)

    # Generate flag name
    if flag_name is None:
        flag_name = f'is_long_{column}'

    # Calculate distribution
    flag_counts = binary_flag.value_counts()

    result_info = {
        'flag_name': flag_name,
        'threshold': threshold,
        'strategy': strategy,
        'n_below': flag_counts.get(0, 0),
        'n_above': flag_counts.get(1, 0),
        'pct_above': (flag_counts.get(1, 0) / len(data)) * 100
    }

    if inplace:
        data[flag_name] = binary_flag
        return result_info
    else:
        return binary_flag, result_info


def print_derived_variable_summary(bin_info=None, flag_info=None):
    if bin_info:
        print("LEAD TIME BINS CREATED")
        print(f"Number of bins: {bin_info['n_bins']}")
        print(f"Bin edges: {bin_info['bin_edges']}")
        print()
        print("Distribution:")
        for label, count in bin_info['distribution'].items():
            pct = bin_info['percentages'][label]
            print(f"  {label:<30} {count:>8,} ({pct:>5.2f}%)")

        if bin_info['empty_bins']:
            print(f"\nWarning: Empty bins found: {bin_info['empty_bins']}")
        else:
            print("\nAll bins contain data")
        print()

    if flag_info:
        print("-" * 70)
        print(f"BINARY FLAG '{flag_info['flag_name']}' CREATED")
        print(f"Threshold ({flag_info['strategy']}): {flag_info['threshold']:.2f}")
        print()
        print("Distribution:")
        print(f"  Below threshold (0): {flag_info['n_below']:>10,} ({100 - flag_info['pct_above']:>5.2f}%)")
        print(f"  Above threshold (1): {flag_info['n_above']:>10,} ({flag_info['pct_above']:>5.2f}%)")

def plot_lead_time_distribution(df, skewness):
    """Plot lead time distribution histogram with KDE."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    ax.hist(df['lead_time'], bins=50, edgecolor='black', alpha=0.7, color='steelblue')
    ax.axvline(df['lead_time'].mean(), color='red', linestyle='--', 
                linewidth=2, label=f"Mean: {df['lead_time'].mean():.1f}")
    ax.axvline(df['lead_time'].median(), color='green', linestyle='--', 
                linewidth=2, label=f"Median: {df['lead_time'].median():.1f}")
    
    ax.set_xlabel('Lead Time (days)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=11, fontweight='bold')
    ax.set_title('Lead Time Distribution (All Bookings)', fontsize=12, fontweight='bold')
    ax.legend()
    ax.grid(alpha=0.3)
    ax.text(0.98, 0.95, f'Skewness: {skewness:.2f}', 
             transform=ax.transAxes, ha='right', va='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    return fig, ax


def plot_lead_time_by_channel(df, stats_by_channel):
    """Plot lead time boxplot by distribution channel."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    channel_data = [df[df['distribution_channel'] == ch]['lead_time'].values 
                    for ch in stats_by_channel.index]
    
    bp = ax.boxplot(channel_data, labels=stats_by_channel.index, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('lightblue')
    
    ax.set_xlabel('Distribution Channel', fontsize=11, fontweight='bold')
    ax.set_ylabel('Lead Time (days)', fontsize=11, fontweight='bold')
    ax.set_title('Lead Time by Distribution Channel', fontsize=12, fontweight='bold')
    ax.tick_params(axis='x', rotation=45)
    ax.grid(alpha=0.3, axis='y')
    
    plt.tight_layout()
    return fig, ax


def plot_lead_time_by_segment(df, stats_by_segment):
    """Plot lead time violin plot by market segment."""
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    segment_order = stats_by_segment.index.tolist()
    sns.violinplot(data=df, y='market_segment', x='lead_time',
                   order=segment_order, ax=ax, hue='market_segment',
                   palette='Set2', legend=False)
    
    ax.set_xlabel('Lead Time (days)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Market Segment', fontsize=11, fontweight='bold')
    ax.set_title('Lead Time by Market Segment', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3, axis='x')
    
    plt.tight_layout()
    return fig, ax


def plot_channel_segment_heatmap(pivot_table):
    """Plot heatmap of channel × segment interaction."""
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    sns.heatmap(pivot_table, annot=True, fmt='.1f', cmap='YlOrRd', 
                cbar_kws={'label': 'Mean Lead Time (days)'}, ax=ax)
    
    ax.set_xlabel('Distribution Channel', fontsize=11, fontweight='bold')
    ax.set_ylabel('Market Segment', fontsize=11, fontweight='bold')
    ax.set_title('Mean Lead Time: Channel × Segment Heatmap', fontsize=12, fontweight='bold')
    ax.tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    return fig, ax


def plot_cancellation_by_bins(cancel_by_bins):
    """Plot cancellation rate by lead time bins."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    bins_order = ['Last-minute (0-7d)', 'Short-term (8-30d)', 'Medium-term (31-90d)', 
                  'Long-term (91-180d)', 'Very long-term (181+d)']
    
    cancel_data = cancel_by_bins.loc[bins_order, 'cancel_rate_pct']
    
    bars = ax.bar(range(len(bins_order)), cancel_data.values, 
                   color=['#2ecc71', '#3498db', '#f39c12', '#e74c3c', '#c0392b'],
                   edgecolor='black', alpha=0.8)
    
    ax.set_xticks(range(len(bins_order)))
    ax.set_xticklabels(bins_order, rotation=45, ha='right')
    ax.set_xlabel('Lead Time Category', fontsize=11, fontweight='bold')
    ax.set_ylabel('Cancellation Rate (%)', fontsize=11, fontweight='bold')
    ax.set_title('Cancellation Rate by Lead Time Bins', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3, axis='y')
    
    # Add value labels on bars
    for i, v in enumerate(cancel_data.values):
        ax.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    return fig, ax


def plot_cancellation_trend(df, corr_coef, window_size=1000):
    """Plot cancellation rate vs lead time with rolling average."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Calculate rolling average for smoother visualization
    df_sorted = df.sort_values('lead_time')
    rolling_cancel = df_sorted['is_canceled'].rolling(window=window_size, center=True).mean() * 100
    
    ax.plot(df_sorted['lead_time'], rolling_cancel, color='darkred', linewidth=2)
    ax.set_xlabel('Lead Time (days)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Cancellation Rate (%)', fontsize=11, fontweight='bold')
    ax.set_title(f'Cancellation Rate vs Lead Time (Rolling Avg, window={window_size})', 
                  fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3)
    ax.text(0.05, 0.95, f'Correlation: r={corr_coef:.3f}', 
             transform=ax.transAxes, ha='left', va='top',
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
    
    plt.tight_layout()
    return fig, ax


def plot_cancellation_by_channel(cancel_by_channel):
    """Plot cancellation rate by distribution channel."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    channel_cancel_sorted = cancel_by_channel.sort_values('cancel_rate_pct', ascending=False)
    
    bars = ax.barh(range(len(channel_cancel_sorted)), 
                    channel_cancel_sorted['cancel_rate_pct'].values,
                    color='coral', edgecolor='black', alpha=0.8)
    
    ax.set_yticks(range(len(channel_cancel_sorted)))
    ax.set_yticklabels(channel_cancel_sorted.index)
    ax.set_xlabel('Cancellation Rate (%)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Distribution Channel', fontsize=11, fontweight='bold')
    ax.set_title('Cancellation Rate by Distribution Channel', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3, axis='x')
    
    # Add value labels
    for i, v in enumerate(channel_cancel_sorted['cancel_rate_pct'].values):
        ax.text(v + 1, i, f'{v:.1f}%', va='center', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    return fig, ax


def plot_cancellation_by_segment(cancel_by_segment):
    """Plot cancellation rate by market segment."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    segment_cancel_sorted = cancel_by_segment.sort_values('cancel_rate_pct', ascending=False)
    
    bars = ax.barh(range(len(segment_cancel_sorted)), 
                    segment_cancel_sorted['cancel_rate_pct'].values,
                    color='skyblue', edgecolor='black', alpha=0.8)
    
    ax.set_yticks(range(len(segment_cancel_sorted)))
    ax.set_yticklabels(segment_cancel_sorted.index)
    ax.set_xlabel('Cancellation Rate (%)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Market Segment', fontsize=11, fontweight='bold')
    ax.set_title('Cancellation Rate by Market Segment', fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3, axis='x')
    
    # Add value labels
    for i, v in enumerate(segment_cancel_sorted['cancel_rate_pct'].values):
        ax.text(v + 1, i, f'{v:.1f}%', va='center', fontweight='bold', fontsize=9)
    
    plt.tight_layout()
    return fig, ax


def plot_channel_effectiveness_matrix(channel_effectiveness, median_lead, median_cancel):
    """Plot channel effectiveness matrix scatter plot."""
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    scatter = ax.scatter(channel_effectiveness['avg_lead_time'], 
                         channel_effectiveness['cancel_rate_pct'],
                         s=channel_effectiveness['total_bookings']/50,
                         alpha=0.6, c=range(len(channel_effectiveness)),
                         cmap='viridis', edgecolors='black', linewidth=1.5)
    
    # Add labels for each point
    for idx, row in channel_effectiveness.iterrows():
        ax.annotate(idx, (row['avg_lead_time'], row['cancel_rate_pct']),
                    fontsize=8, ha='center')
    
    ax.axvline(median_lead, color='gray', linestyle='--', alpha=0.5, label='Median Lead Time')
    ax.axhline(median_cancel, color='gray', linestyle='--', alpha=0.5, label='Median Cancel Rate')
    
    ax.set_xlabel('Average Lead Time (days)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Cancellation Rate (%)', fontsize=11, fontweight='bold')
    ax.set_title('Channel Effectiveness Matrix', fontsize=12, fontweight='bold')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(alpha=0.3)
    
    # Add quadrant labels
    ax.text(0.02, 0.98, 'Low Lead\nLow Cancel', transform=ax.transAxes,
             ha='left', va='top', fontsize=8, style='italic',
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3))
    ax.text(0.98, 0.98, 'High Lead\nLow Cancel', transform=ax.transAxes,
             ha='right', va='top', fontsize=8, style='italic',
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.3))
    ax.text(0.02, 0.02, 'Low Lead\nHigh Cancel', transform=ax.transAxes,
             ha='left', va='bottom', fontsize=8, style='italic',
             bbox=dict(boxstyle='round', facecolor='orange', alpha=0.3))
    ax.text(0.98, 0.02, 'High Lead\nHigh Cancel', transform=ax.transAxes,
             ha='right', va='bottom', fontsize=8, style='italic',
             bbox=dict(boxstyle='round', facecolor='red', alpha=0.3))
    
    plt.tight_layout()
    return fig, ax