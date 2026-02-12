import os
from openai import OpenAI

# 1. Configuração do Motor (Apontando para o Ollama Local)
client = OpenAI(
    base_url='http://localhost:11434/v1',
    api_key='ollama',
)

# 2. Definição das Pastas
pasta_entrada = "./meus_documentos"  # Onde estão seus textos originais
pasta_saida = "./resumos_prontos"    # Onde os resumos serão salvos

# Cria a pasta de saída se ela não existir
if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)

# 3. O Loop Mágico (Iteração)
print("Iniciando o processamento em lote...")

# Para cada arquivo dentro da pasta de entrada...
for nome_arquivo in os.listdir(pasta_entrada):
    
    # Processa apenas arquivos de texto (.txt)
    if nome_arquivo.endswith(".txt"):
        print(f"Lendo: {nome_arquivo}...")
        
        # Lê o conteúdo do arquivo
        caminho_completo = os.path.join(pasta_entrada, nome_arquivo)
        with open(caminho_completo, "r", encoding="utf-8") as f:
            conteudo_texto = f.read()

        # 4. A Chamada para a IA (O "Garçom")
        resposta = client.chat.completions.create(
            model="meu-modelo-leve", # llama3.1", # O modelo que você instalou
            messages=[
                {"role": "system", "content": "Você é um assistente objetivo. Resuma o texto a seguir em 3 tópicos principais."},
                {"role": "user", "content": conteudo_texto}
            ]
        )

        resumo = resposta.choices[0].message.content

        # 5. Salva o Resultado
        nome_saida = f"Resumo_{nome_arquivo}"
        caminho_saida = os.path.join(pasta_saida, nome_saida)
        
        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(resumo)
            
        print(f"Resumo salvo em: {nome_saida}")

print("Trabalho concluído. O estagiário digital terminou.")