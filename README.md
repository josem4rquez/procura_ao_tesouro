# 🗺️ Jogo do Tesouro com Python e NumPy

Este é um mini projeto simples desenvolvido em Python utilizando a biblioteca **NumPy**, onde o jogador precisa encontrar um tesouro escondido em um mapa gerado aleatoriamente.

## 🎯 Objetivo

O objetivo do jogo é explorar o mapa e encontrar a posição do tesouro no menor número de movimentos possível.

## ⚙️ Como funciona

* Um mapa 7x7 é gerado com números aleatórios.
* O jogador sempre começa na posição `(0, 0)`.
* O tesouro é posicionado aleatoriamente em qualquer lugar do mapa (exceto na posição inicial).
* A cada rodada, o jogador escolhe uma direção para se mover:

  * `cima` ou `c`
  * `baixo` ou `b`
  * `esquerda` ou `e`
  * `direita` ou `d`
* O jogo valida se o movimento está dentro dos limites do mapa.
* A pontuação aumenta a cada movimento realizado.
* O jogo termina quando o jogador encontra o tesouro.

## 🧠 Conceitos utilizados

* Manipulação de arrays com **NumPy**
* Estruturas de repetição (`while`)
* Condicionais (`if`, `else`)
* Tuplas para representar posições
* Dicionários para mapear movimentos
* Validação de entrada do usuário

## 🖥️ Exemplo de execução

O mapa é exibido no terminal, onde:

* `P` representa a posição atual do jogador
* Os números representam o terreno

```
Mapa Atual:
 P  3  5  2  8  1  4
 6  7  2  9  3  5  1
 ...
```

## 🚀 Tecnologias utilizadas

* Python
* NumPy

## 📌 Possíveis melhorias

* Adicionar dicas de proximidade do tesouro
* Criar níveis de dificuldade (mapas maiores)
* Interface gráfica (usando Tkinter ou Pygame)
* Sistema de ranking ou histórico de pontuação

## 📚 Aprendizado

Este projeto é ideal para iniciantes que estão aprendendo:

* Lógica de programação
* Manipulação de matrizes
* Interação com o usuário via terminal

---

💡 Projeto desenvolvido para prática de programação e aprendizado em análise de dados com Python.
