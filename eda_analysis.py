import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

def load_and_profile(filepath):
    """تحميل البيانات ومعالجة القيم المفقودة (المهمة 1)"""
    df = pd.read_csv(filepath)
    
    # معالجة القيم المفقودة بالوسيط (Median Imputation)
    cols_with_nan = ['study_hours_weekly', 'commute_minutes']
    for col in cols_with_nan:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())
    
    # إنشاء تقرير تعريفي
    with open('output/data_profile.txt', 'w', encoding='utf-8') as f:
        f.write(f"Dataset Shape: {df.shape}\n\n")
        f.write("--- Data Types ---\n" + str(df.dtypes) + "\n\n")
        f.write("--- Missing Values After Cleaning ---\n" + str(df.isnull().sum()) + "\n")
    
    return df

def plot_distributions(df):
    """تحليل التوزيع (المهمة 2 + المستوى 1)"""
    # 1. المخططات التكرارية الأساسية مع KDE
    for col in ['gpa', 'study_hours_weekly', 'attendance_pct']:
        plt.figure(figsize=(10, 6))
        sns.histplot(df[col], kde=True, color='teal')
        plt.title(f'Distribution of {col}')
        plt.savefig(f'output/{col}_dist.png')
        plt.close()

    # 2. المستوى 1: مخطط الكمان (Violin Plot) للمقارنة بين الأقسام
    if 'department' in df.columns:
        plt.figure(figsize=(12, 6))
        sns.violinplot(x='department', y='gpa', data=df, inner="quartile", palette="muted")
        plt.title('GPA Distribution across Departments (Violin Plot)')
        plt.savefig('output/gpa_violin_dept.png')
        plt.close()
        
        # مخطط الصندوق (Boxplot) للمقارنة التقليدية
        plt.figure(figsize=(12, 6))
        sns.boxplot(x='department', y='gpa', data=df)
        plt.title('GPA Boxplot by Department')
        plt.savefig('output/gpa_boxplot_dept.png')
        plt.close()

def plot_correlations(df):
    """تحليل الارتباط (المهمة 3)"""
    numeric_df = df.select_dtypes(include=[np.number])
    plt.figure(figsize=(12, 8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Heatmap')
    plt.savefig('output/correlation_heatmap.png')
    plt.close()

def run_hypothesis_tests(df):
    """اختبار الفرضيات (المهمة 4 + المستوى 1)"""
    print("\n--- Hypothesis Testing Results ---")
    
    # 1. T-test: التدريب الميداني والمعدل
    group_yes = df[df['has_internship'] == 'Yes']['gpa']
    group_no = df[df['has_internship'] == 'No']['gpa']
    t_stat, p_t = stats.ttest_ind(group_yes, group_no)
    print(f"T-test (Internship vs GPA) P-value: {p_t:.4f}")

    # 2. Chi-square: القسم والمنحة
    contingency = pd.crosstab(df['department'], df['scholarship'])
    chi2, p_chi, dof, ex = stats.chi2_contingency(contingency)
    print(f"Chi-square (Dept vs Scholarship) P-value: {p_chi:.4f}")

    # 3. المستوى 1: اختبار ANOVA للأقسام
    depts = df['department'].unique()
    groups = [df[df['department'] == d]['gpa'] for d in depts]
    f_stat, p_anova = stats.f_oneway(*groups)
    print(f"ANOVA (GPA across Departments) P-value: {p_anova:.4f}")

    # تصحيح Bonferroni إذا كان هناك فرق معنوي
    if p_anova < 0.05:
        num_comparisons = len(depts) * (len(depts) - 1) / 2
        bonferroni_alpha = 0.05 / num_comparisons
        print(f"Significant difference found. Adjusted Bonferroni Alpha: {bonferroni_alpha:.4f}")

def main():
    os.makedirs("output", exist_ok=True)
    filepath = 'data/student_performance.csv'
    
    # تنفيذ المراحل
    df = load_and_profile(filepath)
    plot_distributions(df)
    plot_correlations(df)
    run_hypothesis_tests(df)
    
    print("\n✅ Level 1 (Advanced Statistical Analysis) Tasks Completed!")

if __name__ == "__main__":
    main()