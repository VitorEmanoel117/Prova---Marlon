# Prova---Marlon
Simulação de Arquitetura Serveless AWS

📱 App de Troca de Celulares — Arquitetura Serverless AWS

Este projeto demonstra uma arquitetura serverless para um aplicativo de trocas de celulares entre usuários, similar a um marketplace simplificado. A solução permite que usuários cadastrem ofertas e visualizem aparelhos disponíveis para troca, utilizando uma estrutura totalmente baseada em microsserviços na AWS, com foco em escalabilidade, baixo custo e acoplamento mínimo.

A arquitetura é composta por três funções Lambda, uma fila SQS para processamento assíncrono e um DynamoDB como camada de persistência. A comunicação do cliente é feita via API Gateway, garantindo segurança e um ponto único de entrada.

✅ Funcionalidades Principais

Cadastro de ofertas de troca

Processamento assíncrono das ofertas

Normalização de dados antes de salvar

Consulta de ofertas já publicadas

Filtros simples (marca, modelo, cidade)

✅ Componentes AWS Utilizados
API Gateway

Recebe requisições HTTP do app e direciona para as Lambdas adequadas.

Lambda 1 – CriarOferta

Recebe os dados enviados pelo usuário.

Valida a estrutura básica da oferta.

Envia a oferta para a fila SQS.

Lambda 2 – ProcessarOferta

Consumidora automática da fila.

Normaliza a marca/modelo.

Gera ID da oferta e data.

Salva a oferta no DynamoDB.

Lambda 3 – ListarOfertas

Consulta o DynamoDB.

Retorna lista de ofertas com filtros opcionais.

SQS – FilaOfertas

Garante desacoplamento entre a criação da oferta e seu processamento real, permitindo que o sistema escale sob alta carga sem perda de mensagens.

DynamoDB – Tabela Ofertas

Base NoSQL para armazenar todos os registros de ofertas processadas.
