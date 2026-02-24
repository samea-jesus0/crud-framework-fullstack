# Projeto Flask MVC - Cadastro de Usuarios

Aplicacao simples em Flask para cadastro, listagem, busca e remoção de usuarios, organizada em padrao MVC.

## Integrantes
- Diogo Antonny | RA: 2403613
- Sâmea Silva | RA: 2403698
- Alessandra Shiguemori | RA: 2404075
- Felipe | RA: 2404017

## Tecnologias
- Python 3
- Flask

## Estrutura do Projeto
```text
Python_Flask/
|-- app.py
|-- controllers/
|   `-- UsuarioController.py
|-- services/
|   `-- UsuarioService.py
|-- models/
|   `-- Usuario.py
`-- views/
    `-- index.html
```

## Arquitetura (MVC)
- Model: `models/Usuario.py`
  - Define a entidade `Usuario`.
- Controller: `controllers/UsuarioController.py`
  - Define rotas HTTP e integra View com Service.
- Service: `services/UsuarioService.py`
  - Contem a regra de negocio e armazenamento em memoria.
- View: `views/index.html`
  - Interface HTML para listar, cadastrar, buscar e deletar usuarios.

## Como executar
1. Abra a pasta do projeto:
```powershell
cd c:\Users\Samea\Documents\Python_Flask
```

2. Ative o ambiente virtual:
```powershell
.\venv\Scripts\Activate.ps1
```

3. Execute a aplicacao:
```powershell
python app.py
```

4. Acesse no navegador:
- `http://127.0.0.1:5000/`

## Rotas disponiveis
### Pagina e formularios
- `GET /` - renderiza a pagina principal (`index.html`).
- `POST /usuario` - cadastra usuario via formulario.
- `POST /usuario/busca` - busca usuario por CPF via formulario.
- `POST /usuario/delete` - remove usuario por CPF via formulario.

### API JSON
- `GET /usuarios` - lista todos os usuarios.
- `GET /usuario/<cpf>` - retorna um usuario por CPF.
- `POST /usuario` - cadastra usuario (JSON ou form-data).
- `DELETE /usuario/<cpf>` - remove usuario por CPF.

## Exemplo de requisicao JSON
### Criar usuario
```bash
curl -X POST http://127.0.0.1:5000/usuario \
  -H "Content-Type: application/json" \
  -d '{
    "id_usuario": "1",
    "nome": "Ana",
    "email": "ana@email.com",
    "senha": "123456",
    "cpf": "12345678900"
  }'
```

### Buscar usuario por CPF
```bash
curl http://127.0.0.1:5000/usuario/12345678900
```

### Deletar usuario por CPF
```bash
curl -X DELETE http://127.0.0.1:5000/usuario/12345678900
```

## Observacoes
- Os dados estao em memoria (lista Python). Ao reiniciar a aplicacao, os usuarios cadastrados sao perdidos.
- O projeto e didatico e pode ser evoluido para banco de dados e validacoes adicionais.
