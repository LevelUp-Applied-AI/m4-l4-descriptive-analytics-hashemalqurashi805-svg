import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.power import TTestIndPower

def run_level_3_analysis(filepath):
    df = pd.read_csv(filepath)
    print("🧪 Starting Level 3: Statistical Simulation...")

    # 1. فاصل الثقة التمهيدي (Bootstrapping 10,000 times)
    # سنحسب متوسط الـ GPA للطلاب الذين لديهم تدريب
    interns_gpa = df[df['has_internship'] == 'Yes']['gpa'].dropna()
    bootstrapped_means = []
    
    for _ in range(10000):
        sample = np.random.choice(interns_gpa, size=len(interns_gpa), replace=True)
        bootstrapped_means.append(np.mean(sample))
    
    ci_lower = np.percentile(bootstrapped_means, 2.5)
    ci_upper = np.percentile(bootstrapped_means, 97.5)
    
    print(f"\n[1] 95% Bootstrap Confidence Interval for Interns GPA: ({ci_lower:.4f}, {ci_upper:.4f})")

    # 2. تحليل القوة (Power Analysis)
    # كم حجم العينة المطلوب لاكتشاف فرق في المعدل بقوة 80%؟
    effect_size = 0.2  # نعتبر أننا نبحث عن تأثير صغير/متوسط
    alpha = 0.05
    power = 0.8
    
    analysis = TTestIndPower()
    required_n = analysis.solve_power(effect_size=effect_size, power=power, alpha=alpha, ratio=1.0)
    
    print(f"[2] Required Sample Size per group to detect effect: {int(np.ceil(required_n))}")

    # 3. محاكاة بيانات تركيبية (Synthetic Data Simulation)
    # ننشئ بيانات وهمية لنرى هل اختبار الفرضيات سينجح في كشف الحقيقة؟
    np.random.seed(42)
    fake_gpa = np.random.normal(loc=3.0, scale=0.5, size=100)
    t_stat, p_val = stats.ttest_1samp(fake_gpa, 3.0)
    
    print(f"[3] Simulation Test on Synthetic Data (P-value): {p_val:.4f}")
    print("\n✅ Level 3 Analysis Completed!")

if __name__ == "__main__":
    run_level_3_analysis('data/student_performance.csv')