Todas as mudanças notáveis do Sistema de Controle e Tarifação de Estacionamento serão documentadas neste arquivo.

## [1.0.1] - 2026-11-15
### Corrigido
- Adicionado tratamento de exceções (`try/except` e `ValueError`) para impedir o cadastro de veículos com tempo de permanência negativo ou zero.
- Corrigida falha de validação na entrada de opções inválidas no menu principal.

## [1.0.0] - 2026-11-14
### Adicionado
- Implementadas as subclasses `Carro`, `Moto`, `Caminhao`, `CarroEletrico` e `Van` com polimorfismo no cálculo de tarifas.
- Adicionadas funções de filtragem de veículos por categoria e emissão de relatórios financeiros do pátio.
- Adicionada documentação inicial no `README.md`.

## [0.1.0] - 2026-11-13
### Adicionado
- Criação da estrutura inicial do projeto e da classe base `Veiculo` com atributos de placa, modelo e horário de entrada.
