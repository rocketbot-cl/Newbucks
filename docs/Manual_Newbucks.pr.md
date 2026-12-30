



# Newbucks
  
Gerencie faturas eletrônicas, fornecedores e pagamentos, e sincronize com a DIAN a partir do Newbucks.  

*Read this in other languages: [English](Manual_Newbucks.md), [Português](Manual_Newbucks.pr.md), [Español](Manual_Newbucks.es.md)*
  
![banner](imgs/Banner_Newbucks.png o jpg)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### Conectar ao Newbucks
  
Este comando permite que você se conecte ao Newbucks indicando sua API Key e User ID.
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|API Key do Newbucks|Chave de API do Newbucks usada para a conexão.|nb_...|
|User ID|ID do usuário no Newbucks.|00000000-0000-4000-a000-000000000000|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta da conexão. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Nome da variável onde será atribuído o resultado da execução do comando.|result|

### Listar Faturas
  
Obter uma lista de faturas do Newbucks
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|ID do tenant.|00000000-0000-4000-a000-000000000000|
|Busca|Texto para buscar nas faturas|Busca|
|Ano|Filtrar por ano, ex 2026|2026|
|Fornecedor|Filtrar por fornecedor|Fornecedor|
|Tipo|Filtrar por tipo de fatura|Tipo|
|Enviada|Filtrar por status de envio|Selecionar enviada|
|Limite|Quantidade máxima de faturas a retornar|50|
|Offset|Quantidade de faturas a pular (paginação)|0|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Listar Fornecedores
  
Listar os fornecedores de um tenant
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant cujos fornecedores serão listados|00000000-0000-4000-a000-000000000000|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Carregar Fatura
  
Carregar uma fatura no sistema
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant que receberá a fatura|00000000-0000-4000-a000-000000000000|
|Caminho do arquivo|Caminho do arquivo ZIP a carregar|C:/faturas/fatura.zip|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Obter uma Fatura
  
Obter uma fatura do sistema
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant que possui a fatura|00000000-0000-4000-a000-000000000000|
|ID da Fatura|O ID da fatura a obter|ID da Fatura|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Listar Faturas Pendentes
  
Listar todas as faturas pendentes
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant cujas faturas a pagar serão listadas|00000000-0000-4000-a000-000000000000|
|Incluir pagas|Incluir também as faturas que já estão pagas|False|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Marcar fatura como paga
  
Marcar uma fatura como paga
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant que possui a fatura|00000000-0000-4000-a000-000000000000|
|ID da fatura|O ID da fatura a ser marcada como paga|ID da fatura|
|Valor pago|Valor a registrar como pago. Se coincidir com o total, a fatura fica como paga e com saldo 0.|119000.50|
|Data de pagamento|Data do pagamento (AAAA-MM-DD). Se vazio, usa a data atual|2026-10-30|
|Método de pagamento|Código do método de pagamento (ex 10 dinheiro, 31 transferência, 42 depósito). Opcional se vazio, usa 42.|42|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 300 (5 min). Se excedido, o comando gera um erro.|300|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Resumo e estatísticas
  
Obter o resumo e as estatísticas de faturas de um tenant
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant do qual o resumo é obtido|00000000-0000-4000-a000-000000000000|
|Período|Período do resumo (opcional)|Período|
|Data de avaliação|Data de avaliação, ex 2026-10-01 (opcional)|2026-10-01|
|Data de comparação|Data de comparação, ex 2026-09-01 (opcional)|2026-09-01|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado.|result|

### Status de integração ERP
  
Consultar se um ERP (Siigo, Alegra, World Office ou Loggro) está conectado
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|ID do tenant|O ID do tenant cuja integração é consultada|00000000-0000-4000-a000-000000000000|
|ERP|O ERP cuja conexão se deseja consultar|Siigo, Alegra, World Office, Loggro|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 (1 min). Se excedido, o comando gera um erro.|60|
|Atribuir resultado a variável|Variável onde o resultado será armazenado. Exemplo {"connected"false,"username"null}|result|

### Requisição personalizada
  
Chamar qualquer endpoint da API do Newbucks
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Método|Método HTTP da requisição|GET, POST, PUT, PATCH, DELETE|
|ID do tenant|ID do tenant (opcional)|00000000-0000-4000-a000-000000000000|
|Rota|Rota do endpoint, sem a URL base|/invoices/stats|
|Query|Parâmetros extras da URL em formato JSON (opcional)|{"include_paid":"true"}|
|Body|Dados a enviar em formato JSON (opcional, não usado com GET)|{"amount":119000}|
|Tempo para conectar (seg)|Segundos máximos para estabelecer a conexão com o Newbucks. Padrão 30.|30|
|Tempo máximo de resposta (seg)|Segundos máximos de espera da resposta. Padrão 60 para GET e 300 para outros métodos. Se excedido, o comando gera um erro.|300|
|Atribuir resultado a variável|Variável onde a resposta da API será armazenada|result|
