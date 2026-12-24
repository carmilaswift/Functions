"""Generate a compact data-quality report for a CSV file.

Usage:
    python data_quality_report.py caminho/arquivo.csv
"""

import argparse
import csv
from collections import Counter


def analyze_csv(file_path):
    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("O arquivo CSV precisa ter um cabeçalho.")

        rows = list(reader)
        total_rows = len(rows)
        columns = reader.fieldnames

    print("\nRELATÓRIO DE QUALIDADE DOS DADOS")
    print("=" * 38)
    print(f"Linhas analisadas: {total_rows}")
    print(f"Colunas encontradas: {len(columns)}")

    duplicate_count = total_rows - len(
        {tuple(row.get(column, "") for column in columns) for row in rows}
    )
    print(f"Linhas duplicadas: {duplicate_count}")

    print("\nANÁLISE POR COLUNA")
    print("-" * 38)

    for column in columns:
        values = [row.get(column, "") or "" for row in rows]
        missing = sum(1 for value in values if not value.strip())
        unique = len(set(values))

        print(f"\nColuna: {column}")
        print(f"  Valores ausentes: {missing}")
        print(f"  Valores únicos: {unique}")
        print(f"  Preenchimento: {((total_rows - missing) / total_rows * 100):.1f}%"
              if total_rows else "  Preenchimento: N/A")

        common = Counter(value for value in values if value.strip()).most_common(3)
        if common:
            print("  Valores mais frequentes:")
            for value, count in common:
                print(f"    {value!r}: {count}")


def main():
    parser = argparse.ArgumentParser(
        description="Analisa valores ausentes, duplicatas e frequências em um CSV."
    )
    parser.add_argument("arquivo", help="Caminho do arquivo CSV")
    args = parser.parse_args()

    try:
        analyze_csv(args.arquivo)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(1, f"Erro ao analisar o arquivo: {error}\n")


if __name__ == "__main__":
    main()
