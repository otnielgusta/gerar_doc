import os
import glob
import tiktoken
import argparse

# Configurações
MODELO = "gpt-4"                 # ou "gpt-3.5-turbo", "gpt-4o", etc.
ARQUIVO_SAIDA = "documentacao.md"

# Inicializar o encoding do modelo
encoding = tiktoken.encoding_for_model(MODELO)

def contar_tokens(texto: str) -> int:
    tokens = encoding.encode(texto)
    return len(tokens)

def gerar_documentacao(pasta: str, ignorar: list, saida: str):
    arquivos = glob.glob(os.path.join(pasta, "**", "*.py"), recursive=True)
    arquivos = [a for a in arquivos if not any(ignorarada in a for ignorarada in ignorar)]
    total_tokens = 0
    toc = []

    with open(saida, "w", encoding="utf-8") as doc_md:
        doc_md.write("# 📚 Documentação do Projeto\n\n")
        doc_md.write("## Índice\n\n")
        
        for arquivo in arquivos:
            relpath = os.path.relpath(arquivo, pasta)
            anchor = relpath.replace("/", "-").replace(".", "-").lower()
            toc.append(f"- [{relpath}](#{anchor})")
        
        doc_md.write("\n".join(toc))
        doc_md.write("\n\n---\n\n")

        for arquivo in arquivos:
            with open(arquivo, "r", encoding="utf-8") as f:
                codigo = f.read()

            tokens = contar_tokens(codigo)
            total_tokens += tokens

            relpath = os.path.relpath(arquivo, pasta)
            doc_md.write(f"# {relpath}\n\n")
            doc_md.write("```python\n")
            doc_md.write(codigo)
            doc_md.write("\n```\n\n")
            doc_md.write(f"_Tokens: {tokens}_\n\n")
            doc_md.write("---\n\n")
    
    print(f"\n✅ Documentação gerada em '{saida}'")
    print(f"🔢 Total de tokens: {total_tokens}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gera documentação .md de um projeto Python")
    parser.add_argument("pasta", help="Pasta do projeto que deseja documentar")
    parser.add_argument("--ignore", nargs="*", default=[], help="Pastas ou arquivos a ignorar")

    args = parser.parse_args()
    gerar_documentacao(args.pasta, args.ignore, ARQUIVO_SAIDA)

