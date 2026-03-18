import matplotlib.pyplot as plt

# =============================================================================
# 1. Gene Expression Analysis
# =============================================================================

print("="*50)
print("1. GENE EXPRESSION ANALYSIS")
print("="*50)

# 创建包含5个基因的字典
gene_expr = {
    "TP53": 12.4,
    "EGFR": 15.1,
    "BRCA1": 8.2,
    "PTEN": 5.3,
    "ESR1": 10.7
}
print("Initial dictionary:", gene_expr)

# 添加基因 MYC
gene_expr["MYC"] = 11.6
print("After adding MYC:", gene_expr)

# 绘制柱状图
genes = list(gene_expr.keys())
values = list(gene_expr.values())

plt.figure(figsize=(8,5))
plt.bar(genes, values, color='skyblue')
plt.xlabel("Gene")
plt.ylabel("Expression Level")
plt.title("Gene Expression Levels")
# 在柱子上方显示数值
for i, v in enumerate(values):
    plt.text(i, v + 0.2, str(v), ha='center', va='bottom')
plt.show()

# 查询特定基因的表达值
# 在这里修改 gene_of_interest 的值来测试不同基因
gene_of_interest = "BRCA1"   # 可修改此处

if gene_of_interest in gene_expr:
    print(f"The expression of {gene_of_interest} is {gene_expr[gene_of_interest]}")
else:
    print(f"Gene '{gene_of_interest}' not found in dataset.")

# 计算平均表达值
average_expr = sum(gene_expr.values()) / len(gene_expr)
print(f"Average expression level: {average_expr:.2f}\n")
