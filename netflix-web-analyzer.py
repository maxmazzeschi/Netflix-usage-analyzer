import streamlit as st
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from datetime import timedelta
from matplotlib import font_manager

st.set_page_config(page_title="Netflix Report Analyzer", layout="wide")

def parse_duration(duration_str):
    try:
        h, m, s = map(int, duration_str.split(":"))
        return timedelta(hours=h, minutes=m, seconds=s).total_seconds()
    except Exception:
        return 0

def extract_series_or_content(title):
    return title.split(":")[0].strip() if ":" in title else title.strip()

def pie_label_maker(labels, hours, percentages):
    return [f"{label}\n{hour:.1f}h\n{pct:.0f}%" for label, hour, pct in zip(labels, hours, percentages)]

def load_data(csv_file):
    df = pd.read_csv(csv_file)
    df['Duration_sec'] = df['Duration'].apply(parse_duration)
    df['Start Time'] = pd.to_datetime(df['Start Time'])
    df['SeriesOrContent'] = df['Title'].apply(extract_series_or_content)
    return df

def filter_by_date(df, start_date=None, end_date=None):
    if start_date:
        df = df[df['Start Time'] >= pd.to_datetime(start_date)]
    if end_date:
        df = df[df['Start Time'] <= pd.to_datetime(end_date)]
    return df

# Configure font for Japanese characters


# Specify the font you want to use
desired_font = 'Noto Sans CJK JP'

# Force font manager refresh to ensure fonts are detected
font_manager.fontManager.__init__()

# Check if the font is installed
installed_fonts = set(f.name for f in font_manager.fontManager.ttflist)
if desired_font in installed_fonts:
    plt.rcParams['font.family'] = ['Noto Sans CJK JP']
    plt.rcParams['font.sans-serif'] = (['Noto Sans CJK JP'] +
                                       plt.rcParams['font.sans-serif'])
    print(f"Successfully set font to: {desired_font}")
else:
    print(f"Font {desired_font} not found. Available Noto fonts:")
    noto_fonts = [f for f in installed_fonts if 'Noto' in f]
    for font in sorted(noto_fonts):
        print(f"  {font}")
    # Fallback to a font that supports Unicode
    plt.rcParams['font.family'] = ['DejaVu Sans']

st.title("Netflix Report Analyzer")

# Add GitHub repository link and description
st.markdown("""
**Analyze your Netflix viewing patterns with interactive charts and detailed statistics.**

📊 Upload your Netflix data export to get insights into your viewing habits, favorite shows, and watch time across different profiles.

---
🔗 **GitHub Repository**: [maxmazzeschi/Netflix-usage-analyzer](https://github.com/maxmazzeschi/Netflix-usage-analyzer)  
⭐ Star the project if you find it useful!
---
""")

uploaded_file = st.file_uploader("Upload your Netflix viewing history CSV", type="csv")

if uploaded_file:
    df = load_data(uploaded_file)

    st.sidebar.header("Filters")
    min_date = df['Start Time'].min().date()
    max_date = df['Start Time'].max().date()
    start_date = st.sidebar.date_input("Start date", min_value=min_date, max_value=max_date, value=min_date)
    end_date = st.sidebar.date_input("End date", min_value=min_date, max_value=max_date, value=max_date)
    min_hours = st.sidebar.number_input("Minimum hours per slice (pie charts)", min_value=0.0, value=5.0, step=0.5)

    # Global date filter
    df_filt = filter_by_date(df, start_date=start_date, end_date=end_date)
    date_range_str = f"{pd.to_datetime(start_date).strftime('%Y-%m-%d')} to {pd.to_datetime(end_date).strftime('%Y-%m-%d')}"

    st.subheader("Summary")
    st.write(f"Date range: {date_range_str}")
    st.write(f"Profiles: {', '.join(df_filt['Profile Name'].unique())}")
    st.write(f"Devices: {', '.join(df_filt['Device Type'].unique())}")
    st.write(f"Total watch time: {df_filt['Duration_sec'].sum() / 3600:.2f} hours")

    st.subheader("Watch Time by Profile")
    profiles = df_filt['Profile Name'].unique()

    # Per-profile exclusion lists (sorted A-Z)
    st.sidebar.markdown("---")
    st.sidebar.header("Per-profile exclusion lists")
    profile_exclusions = {}
    for profile in profiles:
        df_profile = df_filt[df_filt['Profile Name'] == profile]
        all_series_content = sorted(df_profile['SeriesOrContent'].unique())  # A-Z sort
        excluded_items = st.sidebar.multiselect(
            f"Exclude for {profile}",
            options=all_series_content,
            default=[],
            key=f"exclude_{profile}"
        )
        profile_exclusions[profile] = set(excluded_items)

    # Add GitHub link in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🔗 GitHub Repository")
    st.sidebar.markdown("[⭐ Star this project](https://github.com/maxmazzeschi/Netflix-usage-analyzer)")
    st.sidebar.markdown("[📝 Report issues](https://github.com/maxmazzeschi/Netflix-usage-analyzer/issues)")

    # Recalculate stats for bar chart according to exclusions
    profile_watch_times = []
    for profile in profiles:
        df_profile = df_filt[df_filt['Profile Name'] == profile]
        excluded_items = profile_exclusions.get(profile, set())
        df_profile = df_profile[~df_profile['SeriesOrContent'].isin(excluded_items)]
        total_hours = df_profile['Duration_sec'].sum() / 3600
        profile_watch_times.append((profile, total_hours))
    stats_df = pd.DataFrame(profile_watch_times, columns=['Profile', 'Hours'])
    stats_df = stats_df.set_index('Profile')

    fig, ax = plt.subplots()
    stats_df.plot(kind='bar', ax=ax, legend=False)
    ax.set_ylabel('Hours')
    ax.set_title(f'Watch Time by Profile (hours)\n{date_range_str}')
    st.pyplot(fig)

    st.subheader("Watch Time by Series/Content (Pie Charts Per Profile)")
    for profile in profiles:
        df_profile = df_filt[df_filt['Profile Name'] == profile]
        # Apply profile-specific exclusion
        excluded_items = profile_exclusions.get(profile, set())
        df_profile = df_profile[~df_profile['SeriesOrContent'].isin(excluded_items)]
        if df_profile.empty:
            st.info(f"No data for {profile} after exclusions.")
            continue
        stats = df_profile.groupby('SeriesOrContent')['Duration_sec'].sum() / 3600
        big = stats[stats >= min_hours]
        small = stats[stats < min_hours]
        slices = big.copy()
        other_label = f'Other (<{min_hours:.0f}h)'
        if small.sum() > 0:
            slices[other_label] = small.sum()
        hours = slices.values
        total = hours.sum()
        percentages = hours / total * 100
        labels = pie_label_maker(slices.index, hours, percentages)
        fig, ax = plt.subplots(figsize=(7, 7))
        ax.pie(hours, labels=labels, startangle=90)
        ax.set_title(f'Watch Time by Series/Content for {profile}\n{date_range_str}\n(min {min_hours}h)', pad=40)
        st.pyplot(fig)

        # Table: includes 'Other' and total
        st.markdown(f"**View Time per Series/Content for {profile} (min {min_hours}h, includes 'Other')**")
        table_df = pd.DataFrame({"Series/Content": slices.index, "Hours Viewed": slices.values})
        table_df = table_df.sort_values(by="Series/Content", ascending=True)  # A-Z sort in table
        total_row = pd.DataFrame({"Series/Content": ["Total"], "Hours Viewed": [table_df["Hours Viewed"].sum()]})
        table_df = pd.concat([table_df, total_row], ignore_index=True)
        st.dataframe(table_df, hide_index=True)
else:
    st.info("Please upload a Netflix viewing history CSV file to begin analysis.")

# Footer with additional information
st.markdown("---")
st.markdown("""
### About This Tool

This Netflix Usage Analyzer is an open-source project that helps you understand your viewing patterns. 
Your data is processed locally and never leaves your device.

**🔗 Source Code**: [GitHub Repository](https://github.com/maxmazzeschi/Netflix-usage-analyzer)  
**📧 Developer**: Max Mazzeschi  
**🛡️ Privacy**: All analysis is done locally - your data stays on your device

Found this useful? ⭐ [Star the project on GitHub](https://github.com/maxmazzeschi/Netflix-usage-analyzer) to show your support!
""")

# Add instructions on how to get Netflix data
with st.expander("📋 How to get your Netflix viewing history"):
    st.markdown("""
    1. Go to [Netflix Account Settings](https://www.netflix.com/account)
    2. Scroll down to the "Privacy" section
    3. Click "Download your personal information"
    4. Request your data (this may take a few days)
    5. Once ready, download and extract the ZIP file
    6. Upload the `ViewingActivity.csv` file using the uploader above
    """)

# Add about the developer
with st.expander("👨‍💻 About the Developer"):
    st.markdown("""
    This tool was created by **Max Mazzeschi** as an open-source project to help Netflix users 
    better understand their viewing habits.
    
    **Connect with me:**
    - 🐙 [GitHub](https://github.com/maxmazzeschi)
    - 💼 [LinkedIn](https://linkedin.com/in/maxmazzeschi)
    
    **Other Projects:**
    - Check out my other projects on [GitHub](https://github.com/maxmazzeschi)
    """)