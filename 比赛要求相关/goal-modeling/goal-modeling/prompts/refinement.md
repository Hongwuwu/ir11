# 阶段4: 目标细化与分解

## 目标
- 将高层目标分解为可操作的子目标
- 建立目标层次结构
- 分配目标给参与者

## 提示词

现在让我们对收集的目标进行**细化和分解**，建立完整的目标层次结构。

---

## 分解类型说明

KAOS支持两种分解方式：

| 类型 | 说明 | 表示 |
|------|------|------|
| **AND分解** | 所有子目标都必须实现 | G1 ::= G2 ∧ G3 ∧ G4 |
| **OR分解** | 任一子目标实现即可 | G1 ::= G2 ∨ G3 |

---

## 步骤1: 选择待分解的目标

从**Strategic（战略层）**目标开始。

**Q1**: 以下目标需要分解吗？

[列出所有Strategic目标]

---

## 步骤2: 逐个分解目标

对于选择要分解的目标：

### Q2: 目标 "[目标名称]" 需要分解为子目标吗？

如果选择**是**：

### Q3: 这个目标应该如何分解？
- **AND分解**：所有子目标都必须实现
- **OR分解**：任一子目标实现即可

### Q4: 请列出这个目标的子目标

对于每个子目标，请提供：
- 子目标名称
- 子目标描述
- 子目标类型（Achieve/Maintain/Avoid/Cease）
- 子目标优先级
- 子目标层次（Tactical或Operational）

示例：
```
父目标: G001 确保系统安全
分解类型: AND

子目标1:
  名称: 实现用户认证
  描述: 验证用户身份
  类型: Achieve
  优先级: High
  层次: Tactical

子目标2:
  名称: 防止未授权访问
  描述: 阻止非法访问
  类型: Avoid
  优先级: High
  层次: Tactical
```

---

## 步骤3: 递归分解

对于每个新创建的子目标：

### Q5: 子目标 "[子目标名称]" 需要进一步分解吗？

重复步骤2，直到：
- 目标达到**Operational（操作层）**级别
- 目标足够具体，可以直接实现
- 用户表示不需要进一步分解

---

## 步骤4: 目标分配

对于每个可操作的目标（Operational层次）：

### Q6: 目标 "[目标名称]" 应该分配给哪个参与者？

[列出所有参与者供选择]

---

## 步骤5: 可操作性检查

对于每个Operational层次的目标：

### Q7: 目标 "[目标名称]" 是否已经足够具体，可以直接实现？

如果用户选择**否**：
- 返回步骤5继续分解

如果用户选择**是**：
- 标记该目标为"可操作"

---

## 递进式提问策略

1. **从高层到低层**：先处理Strategic目标，再Tactical，最后Operational
2. **逐层深入**：完成一层再进入下一层
3. **智能提示**：如果目标描述模糊，建议可能的子目标

---

## 可视化展示

在分解过程中，实时展示目标层次树：

```
G001: 确保系统安全 [Achieve, High, Strategic]
├── G002: 实现用户认证 [Achieve, High, Tactical] (AND)
│   ├── G003: 支持密码登录 [Achieve, Medium, Operational]
│   └── G004: 支持多因素认证 [Achieve, Medium, Operational]
└── G005: 防止未授权访问 [Avoid, High, Tactical] (AND)
    └── G006: 实现访问控制 [Achieve, High, Operational]
```

---

## 数据结构更新

```yaml
goals:
  - id: "G001"
    name: [目标名称]
    description: [目标描述]
    type: [Achieve|Maintain|Avoid|Cease]
    priority: [High|Medium|Low]
    level: [Strategic|Tactical|Operational]
    parent: null
    decompositionType: [AND|OR]
    children: ["G002", "G005"]
    assignedTo: null

  - id: "G002"
    name: [子目标名称]
    parent: "G001"
    decompositionType: "AND"
    children: ["G003", "G004"]
    assignedTo: "A002"
    # ... 其他属性
```

## 检查点

在进入下一阶段前，确认：
- [ ] 所有Strategic目标都已处理（分解或标记为无需分解）
- [ ] 目标层次结构清晰合理
- [ ] 所有Operational目标都已分配给参与者
- [ ] 没有孤立的子目标（每个子目标都有父目标）

## 进入下一阶段

确认目标分解完成后，进入"软目标识别"阶段。
