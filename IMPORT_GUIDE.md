# 导入功能使用指南

## 功能说明

PRD系统现在支持直接从结构化文件（JSON/YAML）导入数据，自动填充到UI中，无需手动逐个输入。

## 使用方法

### 1. 准备导入文件

你可以使用以下两种格式的文件：

#### JSON格式（推荐）
- 文件扩展名：`.json`
- 示例文件：`IMPORT_EXAMPLE.json`

#### YAML格式
- 文件扩展名：`.yaml` 或 `.yml`
- 示例文件：`IMPORT_EXAMPLE.yaml`（推荐）或 `templates/contract_fulfillment.yaml`

### 2. 导入操作

**操作步骤：**
1. 点击顶部工具栏的"导入文件"按钮
2. 选择你的JSON或YAML文件
3. 系统会自动解析文件并填充到表单中
4. 根据导入的数据自动设置当前步骤和完成状态

### 3. 导入后的效果

导入成功后，系统会：
- ✅ 自动填充所有业务实体到 Step 1
- ✅ 自动填充所有工作流和角色到 Step 2
- ✅ 自动计算步骤完成状态
- ✅ 自动跳转到合适的步骤（如果Step 1和Step 2都完成，会跳转到Step 3）
- ✅ 左侧业务流程回顾面板会显示导入的内容

## 文件格式要求

### 最小必需字段

```json
{
  "product_name": "产品名称",
  "entities": [],
  "state_machines": [],
  "roles": []
}
```

### 完整格式示例

参考 `IMPORT_EXAMPLE.json` 文件，包含：

- **基本信息**
  - `product_name`: 产品名称
  - `description`: 产品描述

- **业务实体（Step 1）**
  - `entities`: 实体数组
    - `name`: 实体名称
    - `description`: 实体描述
    - `fields`: 字段数组
      - `name`: 字段名称
      - `type`: 字段类型（string/number/date/boolean/array）
      - `description`: 字段描述
      - `required`: 是否必填
    - `business_rules`: 业务规则数组
      - `type`: 规则类型（relation/constraint/validation）
      - `description`: 规则描述

- **工作流（Step 2）**
  - `roles`: 角色数组
    - `name`: 角色名称
    - `description`: 角色描述
    - `permissions`: 权限列表
  - `state_machines`: 状态机数组
    - `name`: 状态机名称
    - `description`: 状态机描述
    - `states`: 状态列表
    - `transitions`: 状态转换数组
      - `from_state`: 起始状态
      - `to_state`: 目标状态
      - `trigger_event`: 触发事件
      - `role`: 执行角色

- **系统实现（Step 3）**
  - `apis`: API数组（可选，通常由系统自动生成）
  - `ui_events`: UI事件数组（可选，通常由系统自动生成）
  - `data_relations`: 数据关系数组（可选）

- **步骤完成状态（自动计算）**
  - `step_completion`: 步骤完成状态对象
    - `step1`: Step 1是否完成
    - `step2`: Step 2是否完成
    - `step3`: Step 3是否完成

## 快速开始示例

### 方式1：使用提供的示例文件

1. 直接使用项目中的 `IMPORT_EXAMPLE.json` 文件
2. 点击"导入文件"按钮
3. 选择 `IMPORT_EXAMPLE.json`
4. 系统会自动填充完整的合同履约管理系统数据

### 方式2：从YAML模板文件导入

1. 使用 `IMPORT_EXAMPLE.yaml` 文件（推荐，与JSON示例内容一致）
2. 或使用 `templates/contract_fulfillment.yaml` 文件
3. 点击"导入文件"按钮
4. 选择该YAML文件
5. 系统会自动解析并填充

### 方式3：自定义文件

1. 参考 `IMPORT_EXAMPLE.json` 的格式
2. 创建你自己的JSON或YAML文件
3. 填写你的业务数据
4. 导入系统

## 导入后的操作

导入成功后，你可以：

1. **查看已导入的数据**
   - 左侧面板会显示业务流程回顾
   - 右侧面板会显示当前步骤的表单内容

2. **继续编辑**
   - 可以在表单中继续添加、修改、删除内容
   - 所有修改会实时保存到PRD数据中

3. **进入下一步**
   - 如果Step 1和Step 2都已导入完成，可以直接进入Step 3
   - Step 3会自动生成技术实现

4. **导出**
   - 可以导出为JSON、YAML或Cursor Prompt格式

## 注意事项

1. **文件编码**：确保文件使用UTF-8编码
2. **数据格式**：确保JSON/YAML格式正确，可以使用在线工具验证
3. **字段类型**：字段类型必须是小写：`string`、`number`、`date`、`boolean`、`array`
4. **业务规则类型**：必须是：`relation`、`constraint`、`validation`
5. **状态转换**：确保`from_state`和`to_state`都在`states`列表中

## 常见问题

### Q: 导入后数据不完整？
A: 检查文件格式是否正确，确保所有必需字段都存在。

### Q: 导入后步骤状态不对？
A: 系统会根据导入的数据自动计算步骤完成状态，如果不对可以手动完成步骤。

### Q: 可以导入部分数据吗？
A: 可以，系统会保留已有的数据，只更新导入的字段。

### Q: 导入会覆盖现有数据吗？
A: 是的，导入会替换当前的PRD数据。建议先导出当前数据作为备份。

## 示例文件位置

- **JSON示例**：`IMPORT_EXAMPLE.json`（项目根目录）
- **YAML示例**：`IMPORT_EXAMPLE.yaml`（项目根目录，推荐）
- **YAML模板**：`templates/contract_fulfillment.yaml`（模板目录）

## 工作流程建议

1. **首次使用**：使用 `IMPORT_EXAMPLE.json` 快速体验完整流程
2. **业务定制**：基于示例文件修改，创建自己的业务数据文件
3. **批量导入**：如果有多个业务场景，可以创建多个JSON/YAML文件，分别导入
4. **版本管理**：将JSON/YAML文件纳入版本控制，方便团队协作

祝你使用愉快！🚀

