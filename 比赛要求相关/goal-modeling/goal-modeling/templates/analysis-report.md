# {{project.name}} 目标模型分析报告

**生成时间**: {{timestamp}}
**模型版本**: 1.0.0
**分析引擎**: 目标建模Skill v1.0.0

---

## 执行摘要

本报告对"{{project.name}}"的目标模型进行了全面的冲突检测、权衡分析和障碍评估。

### 关键发现

| 指标 | 数值 | 说明 |
|------|------|------|
| 目标冲突 | {{conflicts.goalCount}} 个 | 目标之间的直接冲突 |
| 资源冲突 | {{conflicts.resourceCount}} 个 | 参与者资源分配冲突 |
| 依赖冲突 | {{conflicts.dependencyCount}} 个 | 循环依赖等依赖问题 |
| 权衡冲突 | {{tradeoffs.count}} 个 | 质量属性之间的权衡 |
| 高风险障碍 | {{obstacles.highRiskCount}} 个 | 需要优先处理的障碍 |

### 整体评估

- **目标覆盖率**: {{coverage.rating}} ({{coverage.description}})
- **冲突管理**: {{conflictManagement.rating}} ({{conflictManagement.description}})
- **风险准备**: {{riskPreparedness.rating}} ({{riskPreparedness.description}})

---

## 1. 冲突分析

### 1.1 目标冲突 ({{conflicts.goals.length}} 个)

{{#each conflicts.goals}}
#### 冲突 #{{@index}}: {{severity}} 优先级

**冲突ID**: {{id}}
**类型**: 目标冲突
**严重程度**: {{severity}}

**涉及元素**:
{{#each elements}}
- {{this}}
{{/each}}

**冲突描述**:
{{description}}

**影响分析**:
{{#each impact}}
- {{this}}
{{/each}}

**建议解决方案**:
{{#each resolutions}}
{{@index}}. {{this}}
{{/each}}

**优先级建议**: {{prioritySuggestion}}

---
{{/each}}

{{#unless conflicts.goals}}
✅ **未检测到目标冲突**
{{/unless}}

### 1.2 资源冲突 ({{conflicts.resources.length}} 个)

{{#each conflicts.resources}}
#### 冲突 #{{@index}}: {{severity}} 优先级

**冲突ID**: {{id}}
**类型**: 资源冲突
**严重程度**: {{severity}}

**涉及元素**:
{{#each elements}}
- {{this}}
{{/each}}

**冲突描述**:
{{description}}

**建议解决方案**:
{{#each resolutions}}
{{@index}}. {{this}}
{{/each}}

---
{{/each}}

{{#unless conflicts.resources}}
✅ **未检测到资源冲突**
{{/unless}}

### 1.3 依赖冲突 ({{conflicts.dependencies.length}} 个)

{{#each conflicts.dependencies}}
#### 冲突 #{{@index}}: {{severity}} 优先级

**冲突ID**: {{id}}
**类型**: 依赖冲突
**严重程度**: {{severity}}

**涉及元素**:
{{#each elements}}
- {{this}}
{{/each}}

**冲突描述**:
{{description}}

**影响分析**:
{{#each impact}}
- {{this}}
{{/each}}

**建议解决方案**:
{{#each resolutions}}
{{@index}}. {{this}}
{{/each}}

---
{{/each}}

{{#unless conflicts.dependencies}}
✅ **未检测到依赖冲突**
{{/unless}}

---

## 2. 权衡分析

### 2.1 权衡冲突汇总 ({{tradeoffs.length}} 个)

{{#each tradeoffs}}
#### 权衡 #{{@index}}: {{softgoal1}} vs {{softgoal2}}

**冲突的软目标**:
- {{softgoal1}} ({{category1}})
- {{softgoal2}} ({{category2}})

**分析**:

对 {{softgoal1}} 的影响:
{{#each impacts1}}
- {{goal}}: {{contribution}}
{{/each}}

对 {{softgoal2}} 的影响:
{{#each impacts2}}
- {{goal}}: {{contribution}}
{{/each}}

**权衡建议**:

| 方案 | {{softgoal1}} | {{softgoal2}} | 建议 |
|------|--------------|--------------|------|
| 方案A | {{impact1_A}} | {{impact2_A}} | {{recommendation_A}} |
| 方案B | {{impact1_B}} | {{impact2_B}} | {{recommendation_B}} |
| 方案C | {{impact1_C}} | {{impact2_C}} | {{recommendation_C}} |

**最终建议**: {{finalRecommendation}}

**缓解措施**:
{{#each mitigations}}
- {{this}}
{{/each}}

---
{{/each}}

{{#unless tradeoffs}}
✅ **未检测到需要权衡的软目标冲突**
{{/unless}}

---

## 3. 障碍分析

### 3.1 按风险等级分组

#### 高风险障碍 ({{obstacles.highRisk.length}} 个) - 需要立即关注

{{#each obstacles.highRisk}}
##### 障碍: {{id}}

**关联目标**: {{goalId}} ({{goalName}})
**类型**: {{type}}
**可能性**: {{likelihood}}
**影响**: {{impact}}
**风险等级**: 高

**描述**:
{{description}}

**缓解措施**:
{{#each mitigations}}
{{@index}}. {{this}}
{{/each}}

---
{{/each}}

{{#unless obstacles.highRisk}}
✅ **无高风险障碍**
{{/unless}}

#### 中风险障碍 ({{obstacles.mediumRisk.length}} 个)

{{#each obstacles.mediumRisk}}
##### 障碍: {{id}}

**关联目标**: {{goalId}}
**类型**: {{type}}
**可能性**: {{likelihood}}
**影响**: {{impact}}

**描述**: {{description}}

**缓解措施**: {{mitigation}}

---
{{/each}}

{{#unless obstacles.mediumRisk}}
✅ **无中风险障碍**
{{/unless}}

#### 低风险障碍 ({{obstacles.lowRisk.length}} 个)

{{#each obstacles.lowRisk}}
- **{{id}}**: {{description}} ({{goalId}}, {{type}})
{{/each}}

{{#unless obstacles.lowRisk}}
✅ **无低风险障碍**
{{/unless}}

### 3.2 风险评估矩阵

```
高影响 │ {{#each obstacles.highImpact}} {{id}} ({{riskLevel}})  {{/each}}
      │
────────┼─────────────────
中影响 │ {{#each obstacles.mediumImpact}} {{id}} ({{riskLevel}})  {{/each}}
      │
低影响 │ {{#each obstacles.lowImpact}} {{id}} ({{riskLevel}})  {{/each}}
      │
       └───────────────────
         High    Med     Low
         可能性
```

### 3.3 障碍统计

| 类型 | 高风险 | 中风险 | 低风险 | 合计 |
|------|--------|--------|--------|------|
| Technical | {{obstacles.byType.Technical.high}} | {{obstacles.byType.Technical.medium}} | {{obstacles.byType.Technical.low}} | {{obstacles.byType.Technical.total}} |
| Resource | {{obstacles.byType.Resource.high}} | {{obstacles.byType.Resource.medium}} | {{obstacles.byType.Resource.low}} | {{obstacles.byType.Resource.total}} |
| Organizational | {{obstacles.byType.Organizational.high}} | {{obstacles.byType.Organizational.medium}} | {{obstacles.byType.Organizational.low}} | {{obstacles.byType.Organizational.total}} |
| Environmental | {{obstacles.byType.Environmental.high}} | {{obstacles.byType.Environmental.medium}} | {{obstacles.byType.Environmental.low}} | {{obstacles.byType.Environmental.total}} |

---

## 4. 建议行动计划

### 4.1 高优先级行动项 (立即处理)

{{#each actionItems.high}}
{{@index}}. **{{title}}** ({{relatedElement}})
   - 时间框架: {{timeframe}}
   - 负责人: {{owner}}
   - 行动: {{action}}
   - 预期结果: {{expectedOutcome}}

{{/each}}

{{#unless actionItems.high}}
✅ **无高优先级行动项**
{{/unless}}

### 4.2 中优先级行动项 (本周/本月)

{{#each actionItems.medium}}
{{@index}}. **{{title}}** ({{relatedElement}})
   - 时间框架: {{timeframe}}
   - 负责人: {{owner}}
   - 行动: {{action}}

{{/each}}

{{#unless actionItems.medium}}
✅ **无中优先级行动项**
{{/unless}}

### 4.3 低优先级行动项 (后续跟进)

{{#each actionItems.low}}
- **{{title}}**: {{description}}
{{/each}}

{{#unless actionItems.low}}
✅ **无低优先级行动项**
{{/unless}}

---

## 5. 详细分析

### 5.1 目标一致性分析

**一致性得分**: {{consistency.score}}/100

**评估维度**:

| 维度 | 得分 | 说明 |
|------|------|------|
| 目标类型一致性 | {{consistency.typeConsistency}} | Achieve/Avoid等目标类型是否合理 |
| 层次结构一致性 | {{consistency.hierarchyConsistency}} | 目标分解是否合理 |
| 参与者分配一致性 | {{consistency.assignmentConsistency}} | 目标分配是否合理 |
| 依赖关系一致性 | {{consistency.dependencyConsistency}} | 依赖关系是否清晰 |

**改进建议**:
{{#each consistency.improvements}}
- {{this}}
{{/each}}

### 5.2 软目标覆盖分析

**覆盖得分**: {{softgoalCoverage.score}}/100

**覆盖详情**:

| 软目标 | 正面贡献 | 负面贡献 | 净贡献 | 状态 |
|----|----|----|----|----|
{{#each softgoalCoverage.details}}
| {{name}} | {{positive}} | {{negative}} | {{net}} | {{status}} |
{{/each}}

**未充分支持的软目标**:
{{#each softgoalCoverage.unsupported}}
- {{name}}: {{description}}
{{/each}}

{{#unless softgoalCoverage.unsupported}}
✅ **所有软目标都有充分支持**
{{/unless}}

### 5.3 参与者负载分析

**参与者负载分布**:

| 参与者 | High优先级目标 | Medium优先级目标 | Low优先级目标 | 总计 | 负载评估 |
|----|----|----|----|----|----|
{{#each participantWorkload}}
| {{name}} | {{highCount}} | {{mediumCount}} | {{lowCount}} | {{totalCount}} | {{assessment}} |
{{/each}}

**负载不均的参与者**:
{{#each participantWorkload.imbalanced}}
- **{{name}}**: {{description}}
{{/each}}

{{#unless participantWorkload.imbalanced}}
✅ **参与者负载分布合理**
{{/unless}}

---

## 6. 总结

### 6.1 关键发现

1. **目标层面**:
{{#each summary.goalLevel}}
   - {{this}}
{{/each}}

2. **冲突层面**:
{{#each summary.conflictLevel}}
   - {{this}}
{{/each}}

3. **障碍层面**:
{{#each summary.obstacleLevel}}
   - {{this}}
{{/each}}

### 6.2 整体评估

| 维度 | 评分 | 说明 |
|------|------|------|
| 目标完整性 | {{assessment.completeness.score}} | {{assessment.completeness.description}} |
| 模型一致性 | {{assessment.consistency.score}} | {{assessment.consistency.description}} |
| 可实现性 | {{assessment.achievability.score}} | {{assessment.achievability.description}} |
| 风险可控性 | {{assessment.controllability.score}} | {{assessment.controllability.description}} |

**综合评分**: {{assessment.overall.score}}/100

### 6.3 下一步建议

#### 短期行动 (1-2周)
{{#each nextSteps.shortTerm}}
{{@index}}. {{this}}
{{/each}}

#### 中期规划 (1-2月)
{{#each nextSteps.midTerm}}
{{@index}}. {{this}}
{{/each}}

#### 长期考虑 (3月+)
{{#each nextSteps.longTerm}}
{{@index}}. {{this}}
{{/each}}

---

## 附录A: 冲突检测算法说明

本报告使用以下冲突检测算法：

1. **目标冲突检测**: 识别类型冲突（Achieve vs Avoid）和语义冲突
2. **资源冲突检测**: 分析参与者目标分配的负载
3. **依赖冲突检测**: 检测循环依赖和关键路径
4. **贡献冲突检测**: 分析对同一软目标的相反贡献

## 附录B: 风险评估说明

风险等级 = 可能性 × 影响

| 可能性\影响 | Low | Medium | High |
|------------|-----|--------|------|
| High | 中 | 高 | 高 |
| Medium | 低 | 中 | 高 |
| Low | 低 | 低 | 中 |

## 附录C: 术语表

| 术语 | 说明 |
|------|------|
| **目标冲突** | 两个目标在语义上相互矛盾 |
| **资源冲突** | 同一参与者承担过多高优先级目标 |
| **依赖冲突** | 存在循环依赖或其他依赖问题 |
| **权衡** | 质量属性之间的取舍 |
| **障碍** | 阻碍目标实现的因素 |
| **缓解措施** | 降低障碍风险的行动 |

---

*报告由 目标建模Skill 自动生成*
*基于 KAOS 方法论进行目标建模和分析*
*分析生成时间: {{timestamp}}*
