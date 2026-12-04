---
title: "Multi-Agent Cooperation and Competition in RoboCup"
project_id: robocup-multi-agent
areas: ["multi-agent"]
status: active
draft: false
weight: 2
summary: "Studying cooperation, competition and strategic decision-making among autonomous agents through RoboCup soccer."
---

Studying cooperation, competition and strategic decision-making among autonomous agents through RoboCup soccer.

## Background and objectives

When autonomous agents operate in a shared environment, team performance depends on individual actions, cooperation with teammates and responses to opponents. RoboCup Soccer Simulation 2D provides a testbed for these fundamental multi-agent problems.

## Research approach

Player agents make decisions in response to game situations. One approach searches possible actions and their consequences, then compares them using an evaluation function. Our 2020 study trained a multilayer perceptron to evaluate game situations using sequences of kicks from expert-team logs. It compared teams using the learned function with those using a manually designed function ([paper](https://doi.org/10.1007/s10015-020-00602-w)).

{{< figure src="images/research/robocup-simulation.webp" alt="RoboCup soccer simulation screen" caption="RoboCup soccer simulation screen" >}}

## Published research results

HELIOS, a joint team with Okayama University of Science, won the RoboCup Soccer Simulation 2D competitions in 2022 and 2023. The report on the 2023 competition describes improvements to visual debugging and the use of learned rankings of action candidates in decision-making ([competition report](https://doi.org/10.1007/978-3-031-55015-7_32)).

Although soccer is our experimental setting, action planning, evaluation, cooperation and competition are problems shared by other multi-agent systems.
