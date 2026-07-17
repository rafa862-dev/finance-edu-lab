def exportar_txt(nome_arquivo, conteudo):

    with open(

        nome_arquivo,

        "w",

        encoding = "utf8"

    ) as arquivo:
        
        arquivo.write(conteudo)
    