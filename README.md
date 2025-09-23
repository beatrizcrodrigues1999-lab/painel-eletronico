# Painel Eletrônico com Exibição de Horário, Temperatura e Umidade

Este projeto é um painel eletrônico que exibe o horário, temperatura e umidade local utilizando Raspberry Pi, LED WS2812B (NeoPixel) e sensor BME280. Os dados também são enviados para um servidor remoto.

## Tecnologias

- Python
- Raspberry Pi Zero W
- Sensor BME280
- Fita de LED endereçável WS2812B (NeoPixel)

## Funcionalidades

- Exibição de hora, temperatura e umidade em displays LED.
- Alteração de cores dependendo da temperatura e umidade.
- Envio de dados para servidor remoto para armazenamento ou monitoramento.
- Configuração fácil para diferentes números de LEDs e displays.

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/beatrizcrodrigues1999-lab/painel-eletronico/.git
cd painel_eletronico

2. Instale as dependências
pip install -r requirements.txt

3. Conecte o sensor BME280 e a fita NeoPixel ao Raspberry Pi conforme o código

4. Execute o programa
python painel.py

Observações:
Ajuste os pinos e quantidade de LEDs conforme seu hardware.

Certifique-se de que o Raspberry Pi tenha permissões para acessar os GPIOs.

O envio de dados para servidor remoto depende do endereço configurado no código.

