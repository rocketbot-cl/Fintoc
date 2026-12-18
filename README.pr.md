



# Fintoc
  
Modulo para interagir com o Fintoc a partir do Rocketbot por meio da API REST.  

*Read this in other languages: [English](README.md), [Português](README.pr.md), [Español](README.es.md)*

## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Overview


1. Login Fintoc  
Conecte-se com Fintoc usando sua Secret Key

2. Listar Links  
Enumera todos os Links que você criou. Os Links listados são retornados em ordem, sendo o último Link criado o primeiro.

3. Obter Link  
Obtenha os detalhes de um Link, incluindo contas associadas e seus saldos.

4. Listar Faturas  
Listar todas as faturas

5. Listar Contas  
Lista todas as contas associadas a um Link

6. Obter Conta  
Obter uma conta por seu ID.

7. Listar Movimentos  
Obtém uma lista de movimentos de uma conta dada.

8. Obter Movimento  
Obtenha um movimento por seu ID e o ID da conta a que pertence.  




----
### OS

- windows
- mac
- linux
- docker

### Dependencies
- [**python-requests**](https://pypi.org/project/python-requests/)
### License
  
![MIT](https://camo.githubusercontent.com/107590fac8cbd65071396bb4d04040f76cde5bde/687474703a2f2f696d672e736869656c64732e696f2f3a6c6963656e73652d6d69742d626c75652e7376673f7374796c653d666c61742d737175617265)  
[MIT](http://opensource.org/licenses/mit-license.ph)