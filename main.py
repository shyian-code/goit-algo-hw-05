import timeit

# Завантаження функцій пошуку з файлів
exec(open('bm-search-algo.py').read())
exec(open('kmp-search-algo.py').read())
exec(open('rk-search-algo.py').read())

# Завантаження текстів (передбачається, що файли у папці files/)
def load_text(file_path):
    with open(file_path, 'r', encoding='latin-1') as f:
        return f.read()

text1 = load_text('files/article-01.txt')
text2 = load_text('files/article-02.txt')

# Підрядки для тестування
real_pattern = "алгоритм" # Існуючий підрядок
fake_pattern = "вигаданий_текст_123" # Вигаданий підрядок

def benchmark(search_func, text, pattern):
    return timeit.timeit(lambda: search_func(text, pattern), number=100)

algorithms = [
    ("Boyer-Moore", boyer_moore_search),
    ("KMP", kmp_search),
    ("Rabin-Karp", rabin_karp_search)
]

for name, text in [("Article 1", text1), ("Article 2", text2)]:
    print(f"\n--- {name} ---")
    for algo_name, func in algorithms:
        t_real = benchmark(func, text, real_pattern)
        t_fake = benchmark(func, text, fake_pattern)
        print(f"{algo_name:12} | Існуючий: {t_real:.5f}s | Вигаданий: {t_fake:.5f}s")