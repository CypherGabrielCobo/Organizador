
#Organizador de arquivos em Python

#Importando o PathLib
from pathlib import Path

#Criando categorias dos arquivos que irão estar na pasta
CATEGORIAS = {
    "Imagens": [".jpg", ".jpeg", ".jfif", ".png", ".gif"],
    "Documentos": [".pdf", ".doc", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
}

#Importando o suffix para ler as letras maiusculas e minusculas igualmente
def classificar(arquivo):
    extensao = arquivo.suffix.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return categoria
    return "Outros"


#Pede o caminho da pasta


caminho = input("Caminho da pasta: ").strip().strip('"')
pasta = Path(caminho)

#Usa if e else para evitar erros e mover arquivos para suas devidas pastas 

if not pasta.is_dir():
    print("Essa pasta não existe.")
else:
    arquivos = [item for item in pasta.iterdir() if item.is_file()]

    if not arquivos:
        print("Não há arquivos para organizar.")
    else:
        for arquivo in arquivos:
            print(f"{arquivo.name} -> {classificar(arquivo)}")

        resposta = input("Mover os arquivos? (s/n): ").strip().lower()

        if resposta != "s":
            print("Nada foi movido.")
        else:
            for arquivo in arquivos:
                destino = pasta / classificar(arquivo)
                destino.mkdir(exist_ok=True)
                novo_caminho = destino / arquivo.name

                if novo_caminho.exists():
                    print(f"Pulado (já existe): {arquivo.name}")
                else:
                    arquivo.rename(novo_caminho)
                    print(f"Movido: {arquivo.name}")

