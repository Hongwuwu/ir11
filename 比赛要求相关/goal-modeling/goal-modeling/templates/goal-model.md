# {{project.name}} 目标模型

## 项目概述

**领域**: {{project.domain}}
**描述**: {{project.description}}
**创建时间**: {{timestamp}}
**版本**: 1.0.0

---

## 1. 参与者 (Actors)

### 1.1 参与者列表

| ID | 名称 | 类型 | 描述 | 角色 |
|----|------|------|------|------|
{{#each actors}}
| {{id}} | {{name}} | {{type}} | {{description}} | {{join roles ", "}} |
{{/each}}

### 1.2 角色定义

| ID | 角色名称 | 描述 | 职责 |
|----|----------|------|------|
{{#each roles}}
| {{id}} | {{name}} | {{description}} | {{join responsibilities ", "}} |
{{/each}}

---

## 2. 目标模型

### 2.1 目标层次结构

```
{{goalHierarchy}}
```

### 2.2 目标详细定义

{{#each goals}}
#### {{id}}: {{name}}

- **类型**: {{type}}
- **优先级**: {{priority}}
- **层次**: {{level}}
{{#if parent}}
- **父目标**: {{parent}}
{{/if}}
{{#if decompositionType}}
- **分解类型**: {{decompositionType}}
- **子目标**: {{join children ", "}}
{{/if}}
{{#if assignedTo}}
- **分配给**: {{assignedTo}}
{{/if}}
- **描述**: {{description}}

{{#if obstacles}}
**相关障碍**:
{{#each obstacles}}
- {{this}}
{{/each}}
{{/if}}

---
{{/each}}

### 2.3 目标统计

| 指标 | 数量 |
|------|------|
| 总目标数 | {{goals.totalCount}} |
| Achieve目标 | {{goals.byType.Achieve}} |
| Maintain目标 | {{goals.byType.Maintain}} |
| Avoid目标 | {{goals.byType.Avoid}} |
| Cease目标 | {{goals.byType.Cease}} |
| Strategic目标 | {{goals.byLevel.Strategic}} |
| Tactical目标 | {{goals.byLevel.Tactical}} |
| Operational目标 | {{goals.byLevel.Operational}} |

---

## 3. 软目标 (Softgoals)

| ID | 名称 | 类别 | 描述 |
|----|------|------|------|
{{#each softgoals}}
| {{id}} | {{name}} | {{category}} | {{description}} |
{{/each}}

---

## 4. 依赖关系

| ID | 从 | 到 | 类型 | 目标 | 临界性 |
|----|----|----|----|----|----|
{{#each dependencies}}
| {{id}} | {{from}} ({{actorName from}}) | {{to}} ({{actorName to}}) | {{type}} | {{#if target}}{{target}}{{else}}-{{/if}} | {{criticality}} |
{{/each}}

---

## 5. 贡献关系

### 5.1 贡献关系列表

| ID | 源元素 | 目标软目标 | 贡献类型 |
|----|----|----|----|
{{#each contributions}}
| {{id}} | {{source}} ({{goalName source}}) | {{target}} ({{softgoalName target}}) | {{contributionSymbol type}} |
{{/each}}

### 5.2 贡献关系矩阵

```
                    {{#each softgoals}}{{name}}    {{/each}}
{{#each goals}}
[{{id}}] {{name}}      {{#each this.contributions}}{{contributionSymbol}}    {{/each}}
{{/each}}
```

**符号说明**:
- **++** : Make (完全肯定贡献)
- **+** : Help (部分肯定贡献)
- **-** : Hurt (部分否定贡献)
- **--** : Break (完全否定贡献)

---

## 6. 目标-参与者分配矩阵

| 目标 | 名称 | 分配给 | 状态 |
|----|----|----|----|
{{#each goals}}
{{#if assignedTo}}
| {{id}} | {{name}} | {{assignedTo}} ({{actorName assignedTo}}) | {{status}} |
{{/if}}
{{/each}}

---

## 7. 障碍汇总

### 7.1 按目标分组

{{#each goals}}
{{#if obstacles}}
#### {{id}}: {{name}}

| 障碍ID | 描述 | 类型 | 可能性 | 影响 | 风险等级 |
|----|----|----|----|----|----|
{{#each obstacles}}
| {{id}} | {{description}} | {{type}} | {{likelihood}} | {{impact}} | {{riskLevel}} |
{{/each}}

{{/if}}
{{/each}}

### 7.2 按风险等级排序

| 障碍ID | 关联目标 | 描述 | 类型 | 风险等级 |
|----|----|----|----|----|
{{#each obstaclesSortedByRisk}}
| {{id}} | {{goalId}} | {{description}} | {{type}} | {{riskLevel}} |
{{/each}}

### 7.3 风险评估矩阵

```
高影响 │ {{#each highImpact}} {{id}} {{/each}}
      │
────────┼─────────────────
中影响 │ {{#each mediumImpact}} {{id}} {{/each}}
      │
低影响 │ {{#each lowImpact}} {{id}} {{/each}}
      │
       └───────────────────
         High    Med     Low
         可能性
```

---

## 附录A: 目标类型说明

| 类型 | 符号 | 说明 |
|------|------|------|
| **Achieve** | 达成 | 达成某个期望状态 |
| **Maintain** | 维持 | 维持某个期望状态 |
| **Avoid** | 避免 | 避免某个非期望状态 |
| **Cease** | 终止 | 终止某个当前状态 |

## 附录B: 优先级说明

| 优先级 | 说明 |
|--------|------|
| **High** | 关键目标，必须实现 |
| **Medium** | 重要目标，应该实现 |
| **Low** | 期望目标，可以延后实现 |

## 附录C: 目标层次说明

| 层次 | 说明 |
|------|------|
| **Strategic** | 战略层，业务层面的大目标 |
| **Tactical** | 战术层，子系统或组件目标 |
| **Operational** | 操作层，可直接实现的具体目标 |

## 附录D: 依赖类型说明

| 类型 | 说明 |
|------|------|
| **Goal** | 依赖他人达成某个目标 |
| **Task** | 依赖他人执行某个任务 |
| **Resource** | 依赖他人提供资源 |
| **Softgoal** | 依赖他人满足软目标 |

## 附录E: 软目标类别说明

| 类别 | 说明 | 示例 |
|------|------|------|
| **Performance** | 性能 | 响应时间、吞吐量 |
| **Security** | 安全性 | 数据保护、访问控制 |
| **Usability** | 可用性 | 易用性、学习曲线 |
| **Maintainability** | 可维护性 | 代码质量、文档 |
| **Scalability** | 可扩展性 | 负载能力、增长空间 |
| **Reliability** | 可靠性 | 稳定性、错误率 |

## 附录F: 贡献类型说明

| 类型 | 符号 | 影响程度 |
|------|------|----------|
| **Make** | ++ | 完全肯定贡献，显著提升软目标 |
| **Help** | + | 部分肯定贡献，有助于软目标 |
| **Hurt** | - | 部分否定贡献，不利于软目标 |
| **Break** | -- | 完全否定贡献，严重损害软目标 |

---

*本文档由 目标建模Skill 自动生成*
*KAOS Methodology - Goal-Oriented Requirements Engineering*
