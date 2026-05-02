# Markdown Conversion Scripts

Scripts para converter arquivos Markdown em outros formatos.

## Dependências

Instale as dependências com:

```bash
pip install markdown2 ebooklib weasyprint
```

---

## md_to_pdf.py

Converte um arquivo `.md` em PDF usando `markdown2` e `weasyprint`.

### Uso

```bash
python md_to_pdf.py arquivo.md [saida.pdf]
```

- `arquivo.md` — arquivo Markdown de entrada (obrigatório)
- `saida.pdf` — caminho do PDF gerado (opcional; padrão: mesmo nome do arquivo de entrada com extensão `.pdf`)

### Exemplos

```bash
# Saída gerada automaticamente como "documento.pdf"
python md_to_pdf.py documento.md

# Saída com nome personalizado
python md_to_pdf.py documento.md relatorio.pdf
```

---

## md_to_epub.py

Converte um arquivo `.md` em EPUB usando `markdown2` e `ebooklib`.

### Uso

```bash
python md_to_epub.py arquivo.md [saida.epub]
```

- `arquivo.md` — arquivo Markdown de entrada (obrigatório)
- `saida.epub` — caminho do EPUB gerado (opcional; padrão: mesmo nome do arquivo de entrada com extensão `.epub`)

### Exemplos

```bash
# Saída gerada automaticamente como "documento.epub"
python md_to_epub.py documento.md

# Saída com nome personalizado
python md_to_epub.py documento.md livro.epub
```

---

## md_batch_convert.py

Converte todos os arquivos `.md` de uma pasta, gerando arquivos com o mesmo nome-base em `.pdf` e/ou `.epub`, reaproveitando os scripts existentes.

### Uso

```bash
python md_batch_convert.py pasta [--pdf] [--epub]
```

- `pasta` - diretorio com arquivos Markdown (obrigatorio)
- `--pdf` - gera apenas PDF
- `--epub` - gera apenas EPUB
- sem flags - gera PDF e EPUB

### Exemplos

```bash
# Gerar PDF e EPUB para todos os .md da pasta
python md_batch_convert.py ./docs

# Gerar apenas PDF
python md_batch_convert.py ./docs --pdf

# Gerar apenas EPUB
python md_batch_convert.py ./docs --epub
```
