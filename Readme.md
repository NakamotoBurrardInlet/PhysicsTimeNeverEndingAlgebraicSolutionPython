# Time-Evolving Differential Continued Fraction Simulation

*Language / Idioma / Langue / 言語 / 语言:* [English](#english) | [Español](#espa%C3%B1ol) | [Français](#fran%C3%A7ais) | [日本語](#%E6%97%A5%E6%9C%AC%E8%AA%9E) | [中文](#%E4%B8%AD%E6%96%87)

---

<a name="english"></a>

## 🇬🇧 English

### What Is This For?

This project is a conceptual and numerical exploration of a "master equation" that combines three deep ideas from theoretical physics and mathematics: **time-evolution operators**, **infinite-order differential operators**, and **non-terminating algebraic structures**. It is designed to simulate and visualize how a system behaves when its underlying laws, rates of change, and algebraic structure are all continuously shifting at the same time.

### Makeup of the Equation

$$
\Psi(t) = \underbrace{\left( \mathcal{T} e^{-\frac{i}{\hbar} \int_{t_0}^{t} \hat{H}(\tau)\, d\tau} \right)}_{\text{Physics in time}} \cdot \underbrace{\left( \sum_{k=0}^{\infty} \alpha_k(t) \frac{\mathcal{D}^k}{\mathcal{D}\phi^k} \right)}_{\substack{\text{Unknown continuously} \\ \text{infinite differential}}} \left[ \underbrace{a_0(t) + \cfrac{b_1(t)}{a_1(t) + \cfrac{b_2(t)}{a_2(t) + \ddots}}}_{\substack{\text{Ever-changing, never-ending} \\ \text{algebraic solution}}} \right]
$$

1. **Physics in Time (Time-Evolution Operator):** The Dyson series evolves the state continuously from $t_0$ to $t$ under a time-dependent Hamiltonian $\hat{H}(\tau)$.
2. **Unknown Continuously Infinite Differential:** A formal sum of all orders of derivatives ($k = 0 \to \infty$) with unknown, time-varying weights $\alpha_k(t)$, capturing every order of continuous change simultaneously.
3. **Ever-Changing, Never-Ending Algebraic Solution:** A time-dependent infinite continued fraction whose coefficients $a_n(t)$ and $b_n(t)$ drift perpetually with time.

### The Numerical Solution

Because computers cannot evaluate true infinities, the accompanying Python script truncates and approximates each component:

* **Time Evolution:** Stepped numerically via the trapezoidal rule on a time-varying frequency $\omega(t)$ to compute $U(t) = e^{-i \int_0^t \omega(\tau)\, d\tau}$.
* **Continued Fraction:** Truncated to depth $N = 12$, evaluated from the bottom layer upward with a small epsilon guard against division by zero.
* **Infinite Differential:** Truncated to order $K = 4$ with pseudo-random sinusoidal weights $\alpha_k(t)$ and computed via central finite differences around spatial coordinate $x$.

---

<a name="español"></a>

## 🇪🇸 Español

### ¿Para qué sirve esto?

Este proyecto es una exploración conceptual y numérica de una "ecuación maestra" que combina tres ideas profundas de la física teórica y las matemáticas: **operadores de evolución temporal**, **operadores diferenciales de orden infinito** y **estructuras algebraicas sin fin**. Está diseñado para simular cómo se comporta un sistema cuando sus leyes subyacentes, tasas de cambio y estructura algebraica cambian continuamente al mismo tiempo.

### Composición de la ecuación

$$
\Psi(t) = \underbrace{\left( \mathcal{T} e^{-\frac{i}{\hbar} \int_{t_0}^{t} \hat{H}(\tau)\, d\tau} \right)}_{\text{Física en el tiempo}} \cdot \underbrace{\left( \sum_{k=0}^{\infty} \alpha_k(t) \frac{\mathcal{D}^k}{\mathcal{D}\phi^k} \right)}_{\substack{\text{Diferencial infinito} \\ \text{continuo desconocido}}} \left[ \underbrace{a_0(t) + \cfrac{b_1(t)}{a_1(t) + \cfrac{b_2(t)}{a_2(t) + \ddots}}}_{\substack{\text{Solución algebraica} \\ \text{cambiante e interminable}}} \right]
$$

1. **Física en el tiempo (Operador de evolución temporal):** La serie de Dyson hace evolucionar el estado continuamente desde $t_0$ hasta $t$ bajo un Hamiltoniano dependiente del tiempo $\hat{H}(\tau)$.
2. **Diferencial infinito continuo desconocido:** Una suma formal de derivadas de todos los órdenes ($k = 0 \to \infty$) con pesos desconocidos $\alpha_k(t)$ que varían con el tiempo.
3. **Solución algebraica cambiante e interminable:** Una fracción continua infinita dependiente del tiempo cuyos coeficientes $a_n(t)$ y $b_n(t)$ cambian perpetuamente.

### La solución numérica

El script de Python trunca y aproxima cada componente para su cálculo:

* **Evolución temporal:** Se integra numéricamente una frecuencia variable $\omega(t)$ para obtener el factor de fase $U(t) = e^{-i \int_0^t \omega(\tau)\, d\tau}$.
* **Fracción continua:** Truncada a profundidad $N = 12$ y evaluada de abajo hacia arriba.
* **Diferencial infinito:** Truncado hasta el orden $K = 4$ con pesos sinusoidales pseudoaleatorios $\alpha_k(t)$ y calculado mediante diferencias finitas centrales en la coordenada $x$.

---

<a name="français"></a>

## 🇫🇷 Français

### À quoi cela sert-il ?

Ce projet est une exploration conceptuelle et numérique d'une « équation maîtresse » combinant trois concepts majeurs de la physique théorique : les **opérateurs d'évolution temporelle**, les **opérateurs différentiels d'ordre infini** et les **structures algébriques sans fin**. Il permet de simuler le comportement d'un système dont les lois, les taux de variation et la structure algébrique évoluent tous simultanément.

### Composition de l'équation

$$
\Psi(t) = \underbrace{\left( \mathcal{T} e^{-\frac{i}{\hbar} \int_{t_0}^{t} \hat{H}(\tau)\, d\tau} \right)}_{\text{Physique dans le temps}} \cdot \underbrace{\left( \sum_{k=0}^{\infty} \alpha_k(t) \frac{\mathcal{D}^k}{\mathcal{D}\phi^k} \right)}_{\substack{\text{Différentielle infinie} \\ \text{continue inconnue}}} \left[ \underbrace{a_0(t) + \cfrac{b_1(t)}{a_1(t) + \cfrac{b_2(t)}{a_2(t) + \ddots}}}_{\substack{\text{Solution algébrique} \\ \text{changeante et sans fin}}} \right]
$$

1. **Physique dans le temps :** La série de Dyson décrit l'évolution continue d'un système de $t_0$ à $t$ sous l'effet d'un hamiltonien dépendant du temps $\hat{H}(\tau)$.
2. **Différentielle infinie continue inconnue :** Une somme formelle de dérivées de tous ordres ($k = 0 \to \infty$) pondérées par des fonctions inconnues $\alpha_k(t)$.
3. **Solution algébrique changeante et sans fin :** Une fraction continue infinie dépendant du temps dont les coefficients $a_n(t)$ et $b_n(t)$ dérivent constamment.

### La solution numérique

Le script Python tronque et approche chaque terme :

* **Évolution temporelle :** Intégration numérique d'une fréquence variable $\omega(t)$ pour calculer le facteur de phase $U(t) = e^{-i \int_0^t \omega(\tau)\, d\tau}$.
* **Fraction continue :** Tronquée à la profondeur $N = 12$ et évaluée de la base vers le sommet.
* **Différentielle infinie :** Tronquée à l'ordre $K = 4$ avec des poids sinusoïdaux pseudo-aléatoires $\alpha_k(t)$, calculée par différences finies centrées.

---

<a name="日本語"></a>

## 🇯🇵 日本語

### これは何のためのものか？

本プロジェクトは、理論物理学と数学における3つの深い概念——**時間発展演算子**、**無限階微分演算子**、**終わりのない代数構造**——を組み合わせた「マスター方程式」の概念的・数値的なシミュレーションです。物理法則・変化率・代数構造のすべてが同時に変化し続ける系の振る舞いを可視化することを目的としています。

### 方程式の構成

$$
\Psi(t) = \underbrace{\left( \mathcal{T} e^{-\frac{i}{\hbar} \int_{t_0}^{t} \hat{H}(\tau)\, d\tau} \right)}_{\text{時間における物理}} \cdot \underbrace{\left( \sum_{k=0}^{\infty} \alpha_k(t) \frac{\mathcal{D}^k}{\mathcal{D}\phi^k} \right)}_{\substack{\text{未知の連続的な} \\ \text{無限階微分}}} \left[ \underbrace{a_0(t) + \cfrac{b_1(t)}{a_1(t) + \cfrac{b_2(t)}{a_2(t) + \ddots}}}_{\substack{\text{変化し続ける終わりのない} \\ \text{代数的解}}} \right]
$$

1. **時間における物理（時間発展演算子）：** ダイソン級数により、時間依存ハミルトニアン $\hat{H}(\tau)$ の下で状態が $t_0$ から $t$ へ連続的に発展します。
2. **未知の連続的な無限階微分：** 未知の時間依存係数 $\alpha_k(t)$ を持つ全階数 ($k = 0 \to \infty$) の微分の形式和です。
3. **変化し続ける終わりのない代数的解：** 係数 $a_n(t)$ と $b_n(t)$ が時間とともに変化し続ける無限連分数です。

### 数値解のアプローチ

Pythonスクリプトでは、計算可能にするため各項を有限で打ち切って近似しています：

* **時間発展：** 時間依存周波数 $\omega(t)$ を台形則で積分し、位相因子 $U(t) = e^{-i \int_0^t \omega(\tau)\, d\tau}$ を算出します。
* **連分数：** 深さ $N = 12$ で打ち切り、最深部から上へ向かって評価します。
* **無限階微分：** 階数 $K = 4$ で打ち切り、疑似ランダムな正弦波の重み $\alpha_k(t)$ と中心有限差分を用いて計算します。

---

<a name="中文"></a>

## 🇨🇳 中文

### 这个项目的用途是什么？

本项目是对一个“主方程”的概念性与数值化探索，它结合了理论物理与数学中的三个核心思想：**时间演化算符**、**无穷阶微分算符**以及**永不终止的代数结构**。它旨在模拟当一个系统的底层规律、变化率和代数结构都在同时持续演变时的行为特征。

### 方程的组成

$$
\Psi(t) = \underbrace{\left( \mathcal{T} e^{-\frac{i}{\hbar} \int_{t_0}^{t} \hat{H}(\tau)\, d\tau} \right)}_{\text{时间中的物理}} \cdot \underbrace{\left( \sum_{k=0}^{\infty} \alpha_k(t) \frac{\mathcal{D}^k}{\mathcal{D}\phi^k} \right)}_{\substack{\text{未知的连续} \\ \text{无穷阶微分}}} \left[ \underbrace{a_0(t) + \cfrac{b_1(t)}{a_1(t) + \cfrac{b_2(t)}{a_2(t) + \ddots}}}_{\substack{\text{不断变化且永不终止的} \\ \text{代数解}}} \right]
$$

1. **时间中的物理（时间演化算符）：** 戴森级数描述了系统在随时间变化的哈密顿量 $\hat{H}(\tau)$ 作用下，从 $t_0$ 到 $t$ 的连续演化。
2. **未知的连续无穷阶微分：** 由未知的随时间变化的权重 $\alpha_k(t)$ 组成的全阶数 ($k = 0 \to \infty$) 导数的形式和。
3. **不断变化且永不终止的代数解：** 系数 $a_n(t)$ 和 $b_n(t)$ 随时间不断漂移的无穷连分数。

### 数值求解方法

由于计算机无法直接处理真正的无穷大，Python 脚本对每一部分进行了截断与近似：

* **时间演化：** 使用梯形法则对随时间变化的频率 $\omega(t)$ 进行数值积分，得到相位因子 $U(t) = e^{-i \int_0^t \omega(\tau)\, d\tau}$。
* **连分数：** 截断至深度 $N = 12$，从最底层向上逐层计算，并加入极小值以防除零。
* **无穷阶微分：** 截断至 $K = 4$ 阶，使用伪随机正弦权重 $\alpha_k(t)$ 并通过中心有限差分法在空间坐标 $x$ 处求解。
