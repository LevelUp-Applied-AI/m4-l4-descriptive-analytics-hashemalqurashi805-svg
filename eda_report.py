import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class AutoEDAGenerator:
    def __init__(self, filepath, output_dir="automated_output"):
        """تهيئة الأداة وتحميل البيانات"""
        self.df = pd.read_csv(filepath)
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        print(f"🚀 Loaded dataset: {self.df.shape[0]} rows, {self.df.shape[1]} columns.")

    def run_pipeline(self):
        """تشغيل خط الإنتاج الآلي للتقرير"""
        self._profile_data()
        self._visualize_missing_data()
        self._auto_plot_distributions()
        self._auto_correlation()
        self._detect_outliers_iqr()
        print(f"✅ Automated Report Generated in: '{self.output_dir}'")

    def _profile_data(self):
        """توليد ملف ملخص شامل (المهمة 1 من المستوى 2)"""
        with open(f"{self.output_dir}/data_summary.txt", 'w', encoding='utf-8') as f:
            f.write(f"--- Shape ---\n{self.df.shape}\n\n")
            f.write("--- Column Types ---\n" + str(self.df.dtypes) + "\n\n")
            f.write("--- Null Values ---\n" + str(self.df.isnull().sum()) + "\n")

    def _visualize_missing_data(self):
        """رسم خريطة القيم المفقودة (التصور المفقود)"""
        plt.figure(figsize=(10, 6))
        sns.heatmap(self.df.isnull(), cbar=False, cmap='magma')
        plt.title("Missing Values Heatmap")
        plt.savefig(f"{self.output_dir}/missing_values_map.png")
        plt.close()

    def _auto_plot_distributions(self):
        """رسم التوزيعات لجميع الأعمدة الرقمية تلقائياً"""
        num_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            plt.figure(figsize=(8, 5))
            sns.histplot(self.df[col].dropna(), kde=True, color='darkblue')
            plt.savefig(f"{self.output_dir}/auto_dist_{col}.png")
            plt.close()

    def _auto_correlation(self):
        """خريطة ارتباط آلية"""
        num_df = self.df.select_dtypes(include=[np.number])
        if not num_df.empty:
            plt.figure(figsize=(12, 10))
            sns.heatmap(num_df.corr(), annot=True, cmap='coolwarm')
            plt.savefig(f"{self.output_dir}/auto_correlation_matrix.png")
            plt.close()

    def _detect_outliers_iqr(self):
        """تحديد القيم الشاذة باستخدام IQR (المهمة الأساسية في المستوى 2)"""
        num_cols = self.df.select_dtypes(include=[np.number]).columns
        with open(f"{self.output_dir}/outliers_analysis.txt", 'w') as f:
            for col in num_cols:
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                outliers_count = ((self.df[col] < lower_bound) | (self.df[col] > upper_bound)).sum()
                f.write(f"Column '{col}': {outliers_count} outliers detected.\n")

if __name__ == "__main__":
    # تشغيل الأداة على ملف بيانات الطلاب
    generator = AutoEDAGenerator('data/student_performance.csv')
    generator.run_pipeline()