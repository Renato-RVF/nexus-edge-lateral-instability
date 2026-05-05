# Resumo em Portugues

Este pacote apresenta uma hipotese simples para avaliacao por pesquisadores.

A ideia e testar se a dominancia transversal ou mediolateral do vetor de gravidade estimado por sensores inerciais pode funcionar como um sinal deterministico de instabilidade postural em wearables.

Nao se trata de:

- detector validado de queda,
- detector clinico de Freezing of Gait,
- dispositivo medico,
- recomendacao de tratamento.

Trata-se apenas de uma hipotese matematica simples, criada a partir de telemetria de movimento, que pode ser testada, criticada, refutada ou desenvolvida por grupos qualificados.

O ponto central e:

```text
magnitude = sqrt(axis_v^2 + axis_m^2 + axis_a^2)
w2 = axis_m / magnitude
lateral_dominance = abs(w2)
```

Um limiar candidato inicial seria:

```text
lateral_dominance >= 0.8
```

Esse limiar nao esta validado. Ele deve ser tratado apenas como ponto de partida para testes.

