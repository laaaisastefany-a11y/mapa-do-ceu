# Mapa do Céu 🌌

Programa em Python que calcula a **posição real da Lua e dos planetas** (Vênus, Marte, Júpiter e Saturno) no momento em que é executado e desenha um **mapa polar do céu** mostrando quais astros estão visíveis acima do horizonte.

![Mapa do Céu](mapa.png)

## Como funciona

1. Carrega as efemérides da NASA (`de421.bsp`) com a biblioteca **Skyfield**
2. Define o ponto de observação (latitude e longitude) e o horário atual
3. Calcula a **altitude** e o **azimute** de cada astro
4. Filtra apenas os que estão acima do horizonte (altitude maior que 0)
5. Desenha um gráfico polar: o centro é o ponto mais alto do céu (zênite), a borda é o horizonte e o Norte fica no topo

## Como rodar

```bash
pip install -r requirements.txt
python mapa-do-ceu.py
```

Na primeira execução, o Skyfield baixa o arquivo `de421.bsp` automaticamente.

## Personalizar a localização

No código, altere a latitude e a longitude na linha:

```python
observador = terra + wgs84.latlon(-13.6, -42.9)
```

## Tecnologias

- Python
- Skyfield
- Matplotlib
- NumPy

## Sobre o projeto
Projeto de aprendizado, feito por **Laísa Stefany**, unindo astronomia, matemática e programação.
