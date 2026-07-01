## 1ª Questão

O git merge é uma operação não destrutiva que cria um novo commit para combinar duas ramificações, preservando a linha do tempo e a estrutura do desenvolvimento.  Já o git rebase é uma operação destrutiva que reescreve o histórico, removendo os commits da ramificação de origem e reaplicando um por um no topo da ramificação de destino, o que gera novos hashes para esses commits e resulta em um histórico linear.

---

**Vantagens do git merge:**

- Mantém o registro histórico completo de como os recursos foram desenvolvidos.
- Ideal para ramificações públicas compartilhadas entre vários desenvolvedores, pois evita a reescrita de histórico que poderia causar conflitos para outros usuários.

**Vantagens do git rebase:**

- Cria uma narrativa de commits sequencial, facilitando a leitura do log e a navegação pelo projeto.
- Permite organizar, reordenar ou combinar commits locais, facilitando a integração da equipe.

---

Cenários:

- **Uso do rebase:** Você está trabalhando sozinho em uma feature. Enquanto isso, o desenvolvedor principal fez atualizações na main. Para garantir que seu código está compatível com o mais recente sem criar uma ramificação difícil, você executa `git rebase main`. Isso move seus commits para o topo da main, criando uma linha reta. Se houver conflitos, você os resolve commit a commit. Isso é seguro porque apenas você modifica essa ramificação local.
- **Uso do Merge:** Após finalizar o recurso, você envia a feature para o repositório remoto. Outros desenvolvedores podem estar trabalhando em suas próprias ramificações baseadas no estado anterior da main. Ao integrar a feature de volta à main, usa-se `git merge main feature-login`. Isso cria um ponto de junção claro no histórico, garantindo que o trabalho de todos seja preservado e que ninguém tenha que lidar com a reescrita de commits que já foram compartilhados ou baseados por outros.

## 2ª Questão

- **GET** é utilizado para solicitar dados. As informações ou parâmetros da requisição são anexados diretamente na URL.
- **POST** é utilizado para enviar dados para que o servidor os processe. As informações viajam no corpo da requisição HTTP, ficando invisíveis na URL.

---

Usar POST em formulários que criam ou alteram dados é mais vantajoso em relação a segurança, semântica e capacidade. Como o GET expõe os parâmetros na URL, dados sensíveis ficariam gravados no histórico do navegador, em logs de servidores e seriam facilmente interceptados. Além disso, URLs têm limites de caracteres, o que impede o envio de formulários grandes ou arquivos via GET.

---

Situações:

GET → Uma barra de pesquisa em um e-commerce. Ao pesquisar por um produto, a URL gerada permite que o usuário favorite a página, atualize ou compartilhe o link com os resultados exatos, sem causar nenhuma alteração no sistema.

POST → Uma página de finalização de compra ou um formulário de login. Enviar uma senha ou os dados de um cartão de crédito pela URL via GET seria uma falha de segurança.

## 3ª Questão

O objeto request no Flask é um objeto importado do próprio Flask que representa a requisição HTTP enviada pelo cliente para o seu servidor.

Ele serve como a ponte de comunicação de entrada, permitindo que o código acesse todas as informações que o usuário enviou, como dados de formulários, parâmetros na URL, cabeçalhos (headers), cookies, arquivos anexados e o método HTTP utilizado (GET, POST, etc.).

1. São os dados anexados ao final da URL após um ponto de interrogação, comuns ao usar **GET**. No Flask, esses dados ficam armazenados no dicionário request.args

ex.:

@app.route('/buscar', methods=['GET'])
def buscar():
categoria = request.args.get('categoria', 'Categoria não informada')
return f"Exibindo resultados para a categoria: {categoria}"

b. Quando um usuário preenche um formulário HTML e o envia via **POST**, os dados viajam ocultos no corpo da requisição. No Flask, se extrai esses dados utilizando o dicionário request.form

ex.:

@app.route('/salvar', methods=['POST'])
def salvar_dados():
nome = request.form.get('nome')
email = request.form.get('email')
return f"Usuário {nome} ({email}) registrado com sucesso!"

c. Na própria estrutura da URL contém a informação (ex: `site.com/usuario/123`). Os dados não são extraídos através do objeto request. Em vez disso, define-se uma variável na regra da rota (usando <variavel>) e o Flask passa esse valor diretamente como um argumento para a função.
ex.:

@app.route('/perfil/<username>', methods=['GET'])
def exibir_perfil(username):
return f"Bem-vindo à página de perfil do usuário: {username}"

---

## 4ª Questão

O mecanismo de sessões no Flask permite que a aplicação guarde informações de um usuário específico entre diferentes requisições. Por padrão, o Flask armazena os dados da sessão no navegador do usuário, embutidos em um cookie. Como o cookie fica sob controle do usuário, a secret_key serve para assinar criptograficamente a sessão. 

Limitações: Não serve para armazenar grandes volumes de informações, não se deve colocar dados sensíveis e por o cookie de sessão ser enviado para o servidor em todas as requisições que o navegador faz, isso pode consumir muita banda e deixar as requisições mais lentas