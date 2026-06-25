import pandas as pd
import numpy as np


# 定义评分转换函数
def convert_grade(grade):
    if pd.isna(grade) or grade in ["未交", "D", "长期不来", "缺", ""]:
        return 0
    elif grade == "A+":
        return 10
    elif grade == "A":
        return 8
    elif grade == "A-":
        return 7
    elif grade == "B+":
        return 6
    elif grade == "B":
        return 5
    elif grade == "B-":
        return 4
    elif grade == "C+":
        return 3
    elif grade == "C":
        return 2
    elif grade == "C-":
        return 1
    else:
        return 0


# 读取Excel文件
df = pd.read_excel("students.xlsx")  # 替换为你的实际文件名

# 选择需要评分的列（从第2列开始到倒数第2列，排除姓名和总等级列）
score_columns = df.columns[1:-1]  # 根据你的数据结构调整

# 为每个学生计算总分
df["总分"] = 0

for index, row in df.iterrows():
    total_score = 0
    for col in score_columns:
        grade = row[col]
        total_score += convert_grade(grade)
    df.at[index, "总分"] = total_score

# 显示结果
print("学生成绩统计：")
print(df[["学号", "姓名", "总分"]])

# 可选：保存结果到新的Excel文件
df.to_excel("students_with_scores.xlsx", index=False)
print("\n结果已保存到 students_with_scores.xlsx")

# 显示统计信息
print(f"\n统计信息：")
print(f"平均分: {df['总分'].mean():.2f}")
print(f"最高分: {df['总分'].max()}")
print(f"最低分: {df['总分'].min()}")
print(f"总人数: {len(df)}")
