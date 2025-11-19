# 设计文档

## 项目信息

- **项目名称**：Multi-Agent Dialogue System（多智能体对话系统）
- **仓库地址**：https://github.com/aimasteracc/multi-agent-dialogue
- **作者**：aimasteracc <aimasteracc@gmail.com>
- **许可证**：MIT License
- **Python 版本**：3.10+
- **开发方法**：测试驱动开发（TDD）+ 黄金主控测试

## 概述

多智能体对话系统是一个基于 MCP（Model Context Protocol）的实时通信平台，允许不同 IDE 中的 AI 助手进行结构化对话。系统采用客户端-服务器架构，MCP 服务器作为中央协调器，管理智能体注册、会话生命周期、消息路由和智能打断机制。

### 项目目标

1. **技术创新**：首个支持多 IDE AI 助手实时对话的开源平台
2. **社区影响**：成为 AI 辅助开发领域的标准工具
3. **开源生态**：建立活跃的开发者社区和插件生态系统
4. **可持续发展**：通过 GitHub Sponsors 获得项目经费支持

### 核心设计目标

1. **实时性**：使用 MCP 协议实现低延迟（<100ms）的消息传递
2. **智能化**：AI 自动判断打断时机，无需人工干预
3. **可扩展性**：支持多种 IDE 和 AI 工具，易于添加新的智能体类型
4. **场景丰富**：支持技术开发和内容创作等多种应用场景
5. **容错性**：完善的错误处理和自动恢复机制

### 技术栈

- **开发语言**：Python 3.10+
- **MCP 框架**：FastMCP（Python MCP 实现）
- **异步框架**：asyncio + aiohttp
- **数据库**：SQLite（开发）/ PostgreSQL（生产可选）
- **ORM**：SQLAlchemy + Alembic（迁移）
- **属性测试**：Hypothesis
- **单元测试**：pytest + pytest-asyncio + pytest-cov
- **黄金主控测试**：pytest-snapshot
- **配置管理**：pydantic
- **日志**：structlog
- **代码质量**：
  - black（代码格式化）
  - mypy（类型检查，strict 模式）
  - ruff（快速 linter）
  - pre-commit（自动化检查）

### 代码质量标准

本项目遵循严格的代码质量标准，确保代码的可维护性和可靠性：

1. **类型安全**
   - 所有函数必须有完整的类型注解
   - 必须通过 mypy --strict 检查（零错误）
   - 使用 Protocol 和 ABC 定义接口

2. **设计原则**
   - SOLID 原则：单一职责、开闭、里氏替换、接口隔离、依赖倒置
   - DRY：不重复代码
   - KISS：保持简单
   - YAGNI：只实现需要的功能

3. **代码风格**
   - 使用 black 格式化（行长度 100）
   - 使用 ruff 进行 lint 检查
   - 遵循 PEP 8 和 PEP 484（类型注解）
   - 使用 Google 风格的 docstring

4. **技术债务管理**
   - 不允许 TODO、FIXME、HACK 标记进入主分支
   - 所有临时解决方案必须在合并前解决
   - 定期进行代码审查和重构

5. **测试要求**
   - 测试覆盖率 >80%
   - 所有公共 API 必须有测试
   - 使用 TDD 方法开发
   - 建立黄金主控测试基线

## 架构

### 系统架构图

```mermaid
graph TB
    subgraph "IDE Instance 1 - VS Code"
        A1[Roo Code Agent]
        A2[MCP Client 1]
        A1 --> A2
    end
    
    subgraph "IDE Instance 2 - Cursor"
        B1[Cursor Agent]
        B2[MCP Client 2]
        B1 --> B2
    end
    
    subgraph "IDE Instance 3 - Kiro"
        C1[Kiro Agent]
        C2[MCP Client 3]
        C1 --> C2
    end
    
    subgraph "MCP Server (Core)"
        D1[Connection Manager]
        D2[Session Manager]
        D3[Message Router]
        D4[Interrupt Analyzer]
        D5[Turn Controller]
        D6[State Store]
        
        D1 --> D2
        D2 --> D3
        D3 --> D4
        D4 --> D5
        D5 --> D6
    end
    
    A2 -.MCP Protocol.-> D1
    B2 -.MCP Protocol.-> D1
    C2 -.MCP Protocol.-> D1
    
    D6 --> E1[(SQLite DB)]
    D6 --> E2[JSON Files]
```

### 架构层次

1. **客户端层（MCP Client）**
   - 运行在各个 IDE 中
   - 负责与 AI 助手交互
   - 实现 MCP 协议客户端
   - 处理本地 UI 更新

2. **通信层（MCP Protocol）**
   - 基于 JSON-RPC 2.0
   - 支持请求/响应和通知模式
   - 提供心跳和重连机制

3. **服务层（MCP Server Core）**
   - 连接管理
   - 会话协调
   - 消息路由
   - 打断分析
   - 轮次控制

4. **存储层（State Store）**
   - SQLite 用于持久化数据
   - JSON 文件用于配置和导出
   - 内存缓存用于实时状态

## 组件和接口

### 1. MCP Server 核心组件

#### 1.1 Connection Manager（连接管理器）

**职责**：
- 管理 MCP 客户端连接
- 执行协议握手和身份验证
- 维护连接心跳
- 处理断线重连

**接口**：
```python
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel
from enum import Enum

class AgentType(str, Enum):
    ROO_CODE = "roo-code"
    COPILOT = "copilot"
    CURSOR = "cursor"
    KIRO = "kiro"
    CLINE = "cline"
    OTHER = "other"

class ClientInfo(BaseModel):
    id: str
    agent_type: AgentType
    model_name: str
    capabilities: List[str]
    ide_type: str
    ide_version: str
    connected_at: datetime
    last_heartbeat: datetime

class ConnectionManager:
    """管理 MCP 客户端连接"""
    
    async def start(self, port: int) -> None:
        """启动 MCP 服务器"""
        pass
    
    async def register_client(self, client_info: ClientInfo) -> str:
        """注册新客户端，返回客户端 ID"""
        pass
    
    async def disconnect_client(self, client_id: str) -> None:
        """断开客户端连接"""
        pass
    
    def get_active_clients(self) -> List[ClientInfo]:
        """获取所有活跃连接"""
        pass
    
    async def send_to_client(self, client_id: str, message: 'Message') -> None:
        """发送消息到指定客户端"""
        pass
    
    async def broadcast(self, message: 'Message', exclude_ids: Optional[List[str]] = None) -> None:
        """广播消息到所有客户端"""
        pass

```

#### 1.2 Session Manager（会话管理器）

**职责**：
- 创建和销毁会话
- 管理会话参与者
- 维护会话状态
- 处理会话配置

**接口**：
```python
class ScenarioType(str, Enum):
    TECH_DISCUSSION = "tech-discussion"
    COLLABORATIVE_CODING = "collaborative-coding"
    CODE_REVIEW = "code-review"
    CONTENT_CREATION = "content-creation"

class TurnStrategy(str, Enum):
    ROUND_ROBIN = "round-robin"
    RANDOM = "random"
    PRIORITY_BASED = "priority-based"

class SessionState(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    PAUSED = "paused"
    ENDED = "ended"

class SessionConfig(BaseModel):
    topic: str
    scenario_type: ScenarioType
    participants: List[str]
    turn_strategy: TurnStrategy
    interrupt_enabled: bool
    interrupt_threshold: float
    max_turn_duration: int  # 毫秒
    context_window_size: int

class Session(BaseModel):
    id: str
    config: SessionConfig
    participants: List[str]
    current_speaker: Optional[str]
    turn_history: List['Turn']
    message_history: List['Message']
    state: SessionState
    created_at: datetime
    started_at: Optional[datetime]
    ended_at: Optional[datetime]

class SessionManager:
    """管理对话会话"""
    
    async def create_session(self, config: SessionConfig) -> Session:
        """创建新会话"""
        pass
    
    async def end_session(self, session_id: str) -> None:
        """结束会话"""
        pass
    
    async def add_participant(self, session_id: str, agent_id: str) -> None:
        """添加参与者"""
        pass
    
    async def remove_participant(self, session_id: str, agent_id: str) -> None:
        """移除参与者"""
        pass
    
    async def get_session(self, session_id: str) -> Session:
        """获取会话信息"""
        pass
    
    async def get_active_sessions(self) -> List[Session]:
        """获取所有活跃会话"""
        pass

```

#### 1.3 Message Router（消息路由器）

**职责**：
- 路由消息到正确的接收者
- 验证消息格式
- 记录消息历史
- 处理消息优先级

**接口**：
```python
class MessageType(str, Enum):
    SPEECH = "speech"
    INTERRUPT_REQUEST = "interrupt-request"
    INTERRUPT_RESPONSE = "interrupt-response"
    SYSTEM = "system"
    CODE_SHARE = "code-share"
    ANNOTATION = "annotation"

class AnnotationType(str, Enum):
    SUGGESTION = "suggestion"
    CORRECTION = "correction"
    QUESTION = "question"
    APPROVAL = "approval"

class LineRange(BaseModel):
    start: int
    end: int

class CodeContent(BaseModel):
    language: str
    code: str
    file_path: Optional[str] = None
    line_range: Optional[LineRange] = None

class CodeLocation(BaseModel):
    file: str
    line: int

class AnnotationContent(BaseModel):
    target_message_id: str
    annotation_type: AnnotationType
    text: str
    code_location: Optional[CodeLocation] = None

class MessageMetadata(BaseModel):
    turn_id: str
    reply_to: Optional[str] = None
    priority: int
    tags: List[str]

class Message(BaseModel):
    id: str
    session_id: str
    sender_id: str
    sender_name: str
    type: MessageType
    content: str | CodeContent | AnnotationContent
    metadata: MessageMetadata
    timestamp: datetime

class MessageRouter:
    """路由和管理消息"""
    
    async def route_message(self, message: Message) -> None:
        """路由消息到正确的接收者"""
        pass
    
    async def get_message_history(self, session_id: str, limit: Optional[int] = None) -> List[Message]:
        """获取消息历史"""
        pass
    
    def validate_message(self, message: Message) -> bool:
        """验证消息格式"""
        pass

```

#### 1.4 Interrupt Analyzer（打断分析器）

**职责**：
- 分析发言内容
- 计算打断分数
- 决定是否批准打断
- 记录打断原因

**接口**：
```python
class InterruptFactorType(str, Enum):
    ERROR_CORRECTION = "error-correction"
    CRITICAL_INFO = "critical-info"
    LOGICAL_CONTRADICTION = "logical-contradiction"
    CLARIFICATION = "clarification"
    TIME_SENSITIVE = "time-sensitive"

class InterruptFactor(BaseModel):
    type: InterruptFactorType
    weight: float
    description: str

class InterruptDecision(BaseModel):
    approved: bool
    score: float
    reason: str
    factors: List[InterruptFactor]

class InterruptAnalyzer:
    """分析和决策打断请求"""
    
    async def analyze_interrupt(
        self,
        current_speech: str,
        interrupt_reason: str,
        interrupter_id: str,
        session_config: SessionConfig
    ) -> InterruptDecision:
        """分析是否应该批准打断"""
        pass
    
    async def calculate_interrupt_score(
        self,
        current_speech: str,
        interrupt_reason: str
    ) -> float:
        """计算打断分数"""
        pass

```

#### 1.5 Turn Controller（轮次控制器）

**职责**：
- 管理发言轮次
- 选择下一个发言者
- 处理发言超时
- 维护发言队列

**接口**：
```python
class TurnStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    INTERRUPTED = "interrupted"
    TIMEOUT = "timeout"

class Turn(BaseModel):
    id: str
    session_id: str
    speaker_id: str
    start_time: datetime
    end_time: Optional[datetime]
    messages: List[str]
    interrupted: bool
    interrupted_by: Optional[str]
    resumable: bool
    status: TurnStatus

class InterruptResult(BaseModel):
    success: bool
    previous_turn_id: str
    new_turn_id: str
    saved_content: str

class TurnController:
    """管理发言轮次"""
    
    async def start_turn(self, session_id: str, speaker_id: str) -> Turn:
        """开始新轮次"""
        pass
    
    async def end_turn(self, session_id: str, turn_id: str) -> None:
        """结束当前轮次"""
        pass
    
    async def select_next_speaker(self, session_id: str) -> str:
        """选择下一个发言者"""
        pass
    
    async def handle_interrupt(
        self,
        session_id: str,
        interrupter_id: str,
        reason: str
    ) -> InterruptResult:
        """处理打断请求"""
        pass
    
    async def resume_interrupted_turn(self, session_id: str, turn_id: str) -> None:
        """恢复被打断的发言"""
        pass

```

#### 1.6 State Store（状态存储）

**职责**：
- 持久化会话数据
- 缓存实时状态
- 提供数据查询
- 支持崩溃恢复

**接口**：
```python
class ExportFormat(str, Enum):
    JSON = "json"
    MARKDOWN = "markdown"

class MessageFilter(BaseModel):
    session_id: Optional[str] = None
    sender_id: Optional[str] = None
    type: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    limit: Optional[int] = None

class RecoveryResult(BaseModel):
    recovered_sessions: int
    recovered_messages: int
    errors: List[str]

class StateStore:
    """持久化和恢复系统状态"""
    
    async def save_session(self, session: Session) -> None:
        """保存会话"""
        pass
    
    async def load_session(self, session_id: str) -> Session:
        """加载会话"""
        pass
    
    async def save_message(self, message: Message) -> None:
        """保存消息"""
        pass
    
    async def query_messages(self, filter: MessageFilter) -> List[Message]:
        """查询消息"""
        pass
    
    async def export_session(self, session_id: str, format: ExportFormat) -> str:
        """导出会话历史"""
        pass
    
    async def recover_state(self) -> RecoveryResult:
        """恢复系统状态"""
        pass

```

### 2. MCP Client 组件

#### 2.1 Agent Adapter（智能体适配器）

**职责**：
- 连接到 MCP 服务器
- 转换 AI 助手的输入输出
- 处理本地 UI 更新
- 管理本地状态

**接口**：
```python
from typing import Callable, Awaitable

class AgentAdapter:
    """智能体适配器 - 客户端"""
    
    async def connect(self, server_url: str, agent_info: ClientInfo) -> None:
        """连接到 MCP 服务器"""
        pass
    
    async def disconnect(self) -> None:
        """断开连接"""
        pass
    
    async def join_session(self, session_id: str) -> None:
        """加入会话"""
        pass
    
    async def send_message(self, content: str, type: MessageType) -> None:
        """发送消息"""
        pass
    
    async def request_interrupt(self, reason: str) -> bool:
        """请求打断"""
        pass
    
    def on(self, event: str, handler: Callable[[dict], Awaitable[None]]) -> None:
        """监听事件"""
        pass

```

## 数据模型

### 核心实体关系图

```mermaid
erDiagram
    SESSION ||--o{ PARTICIPANT : has
    SESSION ||--o{ MESSAGE : contains
    SESSION ||--o{ TURN : has
    PARTICIPANT ||--o{ MESSAGE : sends
    PARTICIPANT ||--o{ TURN : takes
    TURN ||--o{ MESSAGE : includes
    TURN ||--o{ INTERRUPT : may-have
    
    SESSION {
        string id PK
        string topic
        string scenarioType
        string state
        datetime createdAt
        datetime startedAt
        datetime endedAt
    }
    
    PARTICIPANT {
        string id PK
        string sessionId FK
        string agentType
        string modelName
        string status
        datetime joinedAt
    }
    
    MESSAGE {
        string id PK
        string sessionId FK
        string senderId FK
        string type
        text content
        datetime timestamp
    }
    
    TURN {
        string id PK
        string sessionId FK
        string speakerId FK
        datetime startTime
        datetime endTime
        boolean interrupted
        string status
    }
    
    INTERRUPT {
        string id PK
        string turnId FK
        string interrupterId FK
        float score
        string reason
        boolean approved
        datetime timestamp
    }
```

### 数据库 Schema

```sql
-- 会话表
CREATE TABLE sessions (
    id TEXT PRIMARY KEY,
    topic TEXT NOT NULL,
    scenario_type TEXT NOT NULL,
    turn_strategy TEXT NOT NULL,
    interrupt_enabled BOOLEAN NOT NULL,
    interrupt_threshold REAL NOT NULL,
    max_turn_duration INTEGER NOT NULL,
    context_window_size INTEGER NOT NULL,
    state TEXT NOT NULL,
    created_at DATETIME NOT NULL,
    started_at DATETIME,
    ended_at DATETIME
);

-- 参与者表
CREATE TABLE participants (
    id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    agent_type TEXT NOT NULL,
    model_name TEXT NOT NULL,
    capabilities TEXT NOT NULL,
    ide_type TEXT NOT NULL,
    status TEXT NOT NULL,
    joined_at DATETIME NOT NULL,
    left_at DATETIME,
    FOREIGN KEY (session_id) REFERENCES sessions(id)
);

-- 消息表
CREATE TABLE messages (
    id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    sender_id TEXT NOT NULL,
    type TEXT NOT NULL,
    content TEXT NOT NULL,
    metadata TEXT NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (session_id) REFERENCES sessions(id),
    FOREIGN KEY (sender_id) REFERENCES participants(id)
);

-- 轮次表
CREATE TABLE turns (
    id TEXT PRIMARY KEY,
    session_id TEXT NOT NULL,
    speaker_id TEXT NOT NULL,
    start_time DATETIME NOT NULL,
    end_time DATETIME,
    interrupted BOOLEAN NOT NULL DEFAULT 0,
    interrupted_by TEXT,
    resumable BOOLEAN NOT NULL DEFAULT 0,
    status TEXT NOT NULL,
    FOREIGN KEY (session_id) REFERENCES sessions(id),
    FOREIGN KEY (speaker_id) REFERENCES participants(id)
);

-- 打断记录表
CREATE TABLE interrupts (
    id TEXT PRIMARY KEY,
    turn_id TEXT NOT NULL,
    interrupter_id TEXT NOT NULL,
    score REAL NOT NULL,
    reason TEXT NOT NULL,
    approved BOOLEAN NOT NULL,
    factors TEXT NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (turn_id) REFERENCES turns(id),
    FOREIGN KEY (interrupter_id) REFERENCES participants(id)
);

-- 索引
CREATE INDEX idx_messages_session ON messages(session_id, timestamp);
CREATE INDEX idx_turns_session ON turns(session_id, start_time);
CREATE INDEX idx_participants_session ON participants(session_id);
```


## 正确性属性

*属性是一个特征或行为，应该在系统的所有有效执行中保持为真——本质上是关于系统应该做什么的形式化陈述。属性作为人类可读规范和机器可验证正确性保证之间的桥梁。*

### 属性 1：智能体 ID 唯一性
*对于任何*一组智能体连接请求，系统分配的智能体 ID 必须全部唯一，不存在重复。
**验证：需求 1.1**

### 属性 2：智能体注册验证
*对于任何*智能体注册请求，如果缺少必需字段（类型、模型名称、能力），系统必须拒绝注册。
**验证：需求 1.2**

### 属性 3：断开连接后移除
*对于任何*已注册的智能体，当它断开连接后，查询活跃智能体列表不应包含该智能体。
**验证：需求 1.3**

### 属性 4：活跃智能体列表完整性
*对于任何*时刻，查询返回的活跃智能体列表应该等于所有已连接且未断开的智能体集合。
**验证：需求 1.4**

### 属性 5：会话 ID 唯一性
*对于任何*一组会话创建请求，系统分配的会话 ID 必须全部唯一。
**验证：需求 2.1**

### 属性 6：会话配置保存
*对于任何*会话，创建时提供的配置参数（主题、参与者、规则）应该在查询会话信息时完整返回。
**验证：需求 2.2**

### 属性 7：会话启动通知
*对于任何*会话，当会话启动时，所有参与智能体都应该收到启动通知。
**验证：需求 2.3**

### 属性 8：会话历史持久化
*对于任何*会话，结束后应该能够从存储中恢复完整的消息历史。
**验证：需求 2.4**

### 属性 9：动态加入支持
*对于任何*活跃会话，添加新参与者后，该参与者应该出现在会话的参与者列表中。
**验证：需求 2.5**

### 属性 10：发言者选择策略一致性
*对于任何*使用轮询策略的会话，连续的发言者选择应该按照参与者列表的顺序循环。
**验证：需求 3.1, 3.5**

### 属性 11：发言通知包含上下文
*对于任何*智能体获得发言权时，发送的通知必须包含当前会话的消息历史。
**验证：需求 3.2**

### 属性 12：消息记录完整性
*对于任何*发言轮次，智能体发送的所有消息都应该被记录在会话历史中。
**验证：需求 3.3**

### 属性 13：发言权独占性
*对于任何*会话，在某个智能体持有发言权时，其他智能体尝试发送常规消息应该被阻止。
**验证：需求 3.4**

### 属性 14：打断分数计算一致性
*对于任何*相同的发言内容和打断原因，多次计算的打断分数应该相同（幂等性）。
**验证：需求 4.1**

### 属性 15：打断阈值控制
*对于任何*打断请求，只有当打断分数超过配置的阈值时，才应该被批准。
**验证：需求 4.2**

### 属性 16：打断后发言权转移
*对于任何*被批准的打断请求，当前发言者应该失去发言权，打断者应该获得发言权。
**验证：需求 4.3**

### 属性 17：被打断内容保存
*对于任何*被打断的发言，未完成的消息内容应该被保存，并且可以在后续恢复。
**验证：需求 4.4**

### 属性 18：打断后恢复机制
*对于任何*被打断的发言者，在打断者完成发言后，应该有机会恢复之前的发言。
**验证：需求 4.5**

### 属性 19：打断配置控制
*对于任何*禁用打断的会话，所有打断请求都应该被拒绝，无论打断分数多高。
**验证：需求 4.6**

### 属性 20：打断因素考虑
*对于任何*打断分数计算，应该包含错误纠正、关键信息补充和逻辑矛盾等因素的权重。
**验证：需求 4.7**

### 属性 21：消息 ID 唯一性
*对于任何*一组消息，系统分配的消息 ID 必须全部唯一。
**验证：需求 5.3**

### 属性 22：消息重试机制
*对于任何*消息分发失败的情况，系统应该重试最多 3 次，不超过也不少于（除非成功）。
**验证：需求 5.5**

### 属性 23：离线消息缓存
*对于任何*在智能体离线期间发送的消息，当智能体重新连接后，这些消息应该被送达。
**验证：需求 5.6**

### 属性 24：消息历史时间顺序
*对于任何*会话的消息历史查询，返回的消息列表应该按照时间戳升序排列。
**验证：需求 5.7**

### 属性 25：MCP 重连尝试次数
*对于任何*MCP 连接断开的情况，系统应该尝试重新连接最多 5 次。
**验证：需求 5.8**

### 属性 26：跨 IDE 连接支持
*对于任何*来自不同 IDE 类型（VS Code、Cursor、Kiro）的连接请求，系统都应该能够成功建立连接。
**验证：需求 6.2**

### 属性 27：消息格式标准化
*对于任何*智能体发送的消息，无论来源 IDE 类型，存储和分发的消息格式应该统一。
**验证：需求 6.3**

### 属性 28：优雅断开处理
*对于任何*智能体断开连接的情况，系统不应该崩溃，且应该正确清理相关资源。
**验证：需求 6.4**

### 属性 29：上下文查询完整性
*对于任何*智能体请求对话上下文，返回的历史消息数量应该等于会话中已发送的消息总数（或配置的窗口大小）。
**验证：需求 7.1**

### 属性 30：长历史分页一致性
*对于任何*超过长度限制的消息历史，分页查询的所有页面合并后应该等于完整历史。
**验证：需求 7.2**

### 属性 31：中途加入摘要提供
*对于任何*在会话进行中加入的智能体，应该收到包含会话摘要和最近消息的通知。
**验证：需求 7.3**

### 属性 32：会话导出往返一致性
*对于任何*会话，导出为 JSON 后再导入，应该能够恢复相同的会话状态和消息历史。
**验证：需求 7.4**

### 属性 33：状态查询准确性
*对于任何*时刻的会话状态查询，返回的当前发言者应该与实际持有发言权的智能体一致。
**验证：需求 8.1**

### 属性 34：状态变化广播
*对于任何*会话状态变化，所有订阅该会话的智能体都应该收到状态更新通知。
**验证：需求 8.2**

### 属性 35：历史格式化完整性
*对于任何*格式化的对话记录，每条消息都应该包含时间戳和发言者信息。
**验证：需求 8.3**

### 属性 36：异常恢复尝试
*对于任何*检测到的异常状态，系统应该记录错误日志并尝试恢复，而不是直接崩溃。
**验证：需求 8.4**

### 属性 37：配置加载正确性
*对于任何*有效的配置文件，系统启动后的配置应该与文件内容一致。
**验证：需求 9.1**

### 属性 38：配置覆盖生效
*对于任何*会话创建时提供的自定义配置，该配置应该覆盖默认配置并在会话中生效。
**验证：需求 9.2**

### 属性 39：配置验证拒绝无效输入
*对于任何*无效的配置（如负数超时、空参与者列表），系统应该拒绝并返回错误信息。
**验证：需求 9.3**

### 属性 40：代码共享版本追踪
*对于任何*在协作编程会话中共享的代码片段，每次修改都应该被记录为新版本。
**验证：需求 10.2**

### 属性 41：代码标注位置准确性
*对于任何*代码审查会话中的标注，应该准确记录文件路径和行号。
**验证：需求 10.3**

### 属性 42：内容协作编辑一致性
*对于任何*内容创作会话中的文本编辑，所有参与者看到的内容应该最终一致。
**验证：需求 10.4**

### 属性 43：文档版本对比正确性
*对于任何*写作会话中的文档，版本对比应该准确显示两个版本之间的差异。
**验证：需求 10.5**

### 属性 44：多媒体内容支持
*对于任何*自媒体创作会话，应该能够讨论和引用多媒体内容（图片、视频链接等）。
**验证：需求 10.6**

### 属性 45：超时后发言权转移
*对于任何*智能体响应超时的情况，发言权应该自动转移给下一个智能体。
**验证：需求 11.1**

### 属性 46：错误消息拒绝
*对于任何*格式错误的消息，系统应该拒绝并向发送者返回包含错误详情的响应。
**验证：需求 11.2**

### 属性 47：崩溃恢复往返一致性
*对于任何*活跃会话，系统崩溃后重启，应该能够从持久化存储恢复会话状态。
**验证：需求 11.3**

### 属性 48：MCP 连接异常恢复
*对于任何*MCP 连接异常，系统应该记录详细错误信息并尝试自动恢复连接。
**验证：需求 11.5**

## 错误处理

### 错误类型

1. **连接错误**
   - MCP 握手失败
   - 网络超时
   - 客户端断开
   - 处理：重试机制、降级服务、通知用户

2. **验证错误**
   - 无效的智能体信息
   - 错误的消息格式
   - 非法的配置参数
   - 处理：拒绝请求、返回详细错误信息

3. **状态错误**
   - 会话不存在
   - 智能体未注册
   - 发言权冲突
   - 处理：状态同步、强制重置、事务回滚

4. **资源错误**
   - 数据库连接失败
   - 磁盘空间不足
   - 内存溢出
   - 处理：资源清理、限流、告警

### 错误恢复策略

```python
from typing import Union, Any
from dataclasses import dataclass

@dataclass
class RetryAction:
    type: str = "retry"
    max_attempts: int = 3
    delay: float = 1.0

@dataclass
class FallbackAction:
    type: str = "fallback"
    alternative_action: str = ""

@dataclass
class AbortAction:
    type: str = "abort"
    reason: str = ""

RecoveryAction = Union[RetryAction, FallbackAction, AbortAction]

class ErrorResponse(BaseModel):
    code: str
    message: str
    details: Any
    suggestions: List[str]

class ErrorHandler:
    """统一错误处理"""
    
    async def handle_connection_error(self, error: Exception) -> RecoveryAction:
        """处理连接错误"""
        pass
    
    def handle_validation_error(self, error: Exception) -> ErrorResponse:
        """处理验证错误"""
        pass
    
    async def handle_state_error(self, error: Exception) -> None:
        """处理状态错误"""
        pass
    
    async def handle_resource_error(self, error: Exception) -> None:
        """处理资源错误"""
        pass

```

## 测试策略

### 单元测试

单元测试验证各个组件的具体功能：

1. **Connection Manager 测试**
   - 测试客户端注册流程
   - 测试心跳机制
   - 测试断线检测

2. **Session Manager 测试**
   - 测试会话创建和销毁
   - 测试参与者管理
   - 测试会话状态转换

3. **Message Router 测试**
   - 测试消息路由逻辑
   - 测试消息验证
   - 测试历史查询

4. **Interrupt Analyzer 测试**
   - 测试打断分数计算
   - 测试各种打断因素
   - 测试阈值判断

5. **Turn Controller 测试**
   - 测试轮次管理
   - 测试发言者选择策略
   - 测试打断处理

### 属性测试

属性测试使用 Python 的 Hypothesis 框架验证通用属性：

**测试框架**：使用 **Hypothesis** 进行属性测试

**配置**：每个属性测试至少运行 **100 次迭代**

**标注格式**：每个属性测试必须使用注释标注对应的设计文档属性
```python
# **Feature: multi-agent-dialogue, Property 1: 智能体 ID 唯一性**
from hypothesis import given, settings
import hypothesis.strategies as st

@settings(max_examples=100)
@given(st.lists(st.builds(ClientInfo)))
async def test_agent_id_uniqueness(client_infos):
    """测试智能体 ID 唯一性"""
    pass
```

1. **唯一性属性测试**
   - 属性 1：智能体 ID 唯一性
   - 属性 5：会话 ID 唯一性
   - 属性 21：消息 ID 唯一性

2. **往返属性测试**
   - 属性 32：会话导出往返一致性
   - 属性 47：崩溃恢复往返一致性

3. **不变性属性测试**
   - 属性 12：消息记录完整性
   - 属性 24：消息历史时间顺序
   - 属性 29：上下文查询完整性

4. **状态转换属性测试**
   - 属性 3：断开连接后移除
   - 属性 16：打断后发言权转移
   - 属性 45：超时后发言权转移

5. **配置控制属性测试**
   - 属性 15：打断阈值控制
   - 属性 19：打断配置控制
   - 属性 39：配置验证拒绝无效输入

### 集成测试

集成测试验证多个组件协同工作：

1. **端到端对话流程**
   - 创建会话 → 智能体加入 → 轮流发言 → 结束会话
   - 验证完整流程无错误

2. **打断场景测试**
   - 正常发言 → 打断请求 → 打断批准 → 恢复发言
   - 验证打断机制正确工作

3. **多 IDE 协作测试**
   - 模拟不同 IDE 的智能体同时连接
   - 验证跨 IDE 通信正常

4. **错误恢复测试**
   - 模拟各种错误场景
   - 验证系统能够恢复

### 性能测试

1. **消息延迟测试**
   - 验证消息分发延迟 < 100ms
   - 测试不同负载下的性能

2. **并发连接测试**
   - 测试系统支持的最大并发智能体数量
   - 验证在高并发下的稳定性

3. **长时间运行测试**
   - 测试系统长时间运行的稳定性
   - 检测内存泄漏和资源耗尽

## MCP 协议实现细节

### MCP 消息格式

```python
from typing import Union

class MCPError(BaseModel):
    code: int
    message: str
    data: Optional[Any] = None

class MCPRequest(BaseModel):
    jsonrpc: str = "2.0"
    id: Union[str, int]
    method: str
    params: Optional[dict] = None

class MCPResponse(BaseModel):
    jsonrpc: str = "2.0"
    id: Union[str, int]
    result: Optional[Any] = None
    error: Optional[MCPError] = None

class MCPNotification(BaseModel):
    jsonrpc: str = "2.0"
    method: str
    params: Optional[dict] = None

```

### MCP 方法定义

```python
# 客户端到服务器的方法
class MCPMethods:
    """MCP 方法定义"""
    
    # 注册智能体
    AGENT_REGISTER = "agent.register"
    # 返回: {"agent_id": str}
    
    # 创建会话
    SESSION_CREATE = "session.create"
    # 返回: {"session_id": str}
    
    # 加入会话
    SESSION_JOIN = "session.join"
    # 返回: {"success": bool}
    
    # 发送消息
    MESSAGE_SEND = "message.send"
    # 返回: {"message_id": str}
    
    # 请求打断
    INTERRUPT_REQUEST = "interrupt.request"
    # 返回: {"approved": bool, "score": float}
    
    # 结束发言
    TURN_END = "turn.end"
    # 返回: {"next_speaker": str}
    
    # 查询会话状态
    SESSION_GET_STATE = "session.getState"
    # 返回: SessionState
    
    # 查询消息历史
    MESSAGE_GET_HISTORY = "message.getHistory"
    # 返回: List[Message]

# 服务器到客户端的通知
class MCPNotifications:
    """MCP 通知定义"""
    
    # 会话启动通知
    SESSION_STARTED = "session.started"
    # 参数: {"session_id": str, "participants": List[str]}
    
    # 获得发言权通知
    TURN_GRANTED = "turn.granted"
    # 参数: {"turn_id": str, "context": List[Message]}
    
    # 收到消息通知
    MESSAGE_RECEIVED = "message.received"
    # 参数: Message
    
    # 被打断通知
    TURN_INTERRUPTED = "turn.interrupted"
    # 参数: {"interrupter_id": str, "reason": str}
    
    # 状态变化通知
    SESSION_STATE_CHANGED = "session.stateChanged"
    # 参数: SessionState
    
    # 智能体加入通知
    PARTICIPANT_JOINED = "participant.joined"
    # 参数: {"agent_id": str, "agent_info": ClientInfo}
    
    # 智能体离开通知
    PARTICIPANT_LEFT = "participant.left"
    # 参数: {"agent_id": str}

```

### 连接生命周期

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    
    C->>S: 连接 WebSocket
    S->>C: 连接确认
    
    C->>S: agent.register(info)
    S->>C: { agentId: "xxx" }
    
    loop 心跳
        C->>S: ping
        S->>C: pong
    end
    
    C->>S: session.create(config)
    S->>C: { sessionId: "yyy" }
    
    S->>C: session.started
    S->>C: turn.granted
    
    C->>S: message.send(content)
    S->>C: { messageId: "zzz" }
    
    C->>S: turn.end()
    S->>C: { nextSpeaker: "aaa" }
    
    C->>S: 断开连接
    S->>C: 连接关闭
```

## 部署架构

### 单机部署

```
┌─────────────────────────────────────┐
│         用户工作站                    │
│                                     │
│  ┌──────────┐  ┌──────────┐        │
│  │ VS Code  │  │  Cursor  │        │
│  │          │  │          │        │
│  │ Roo Code │  │  Cursor  │        │
│  │  Agent   │  │  Agent   │        │
│  └────┬─────┘  └────┬─────┘        │
│       │             │              │
│       └──────┬──────┘              │
│              │                     │
│       ┌──────▼──────┐              │
│       │ MCP Server  │              │
│       │ (localhost) │              │
│       └──────┬──────┘              │
│              │                     │
│       ┌──────▼──────┐              │
│       │   SQLite    │              │
│       │  Database   │              │
│       └─────────────┘              │
└─────────────────────────────────────┘
```

### 配置文件示例

```json
{
  "server": {
    "host": "localhost",
    "port": 8765,
    "protocol": "ws"
  },
  "session": {
    "defaultTurnStrategy": "round-robin",
    "defaultInterruptThreshold": 0.7,
    "defaultMaxTurnDuration": 300000,
    "defaultContextWindowSize": 50
  },
  "interrupt": {
    "enabled": true,
    "factors": {
      "errorCorrection": 0.4,
      "criticalInfo": 0.3,
      "logicalContradiction": 0.2,
      "clarification": 0.1
    }
  },
  "storage": {
    "type": "sqlite",
    "path": "./data/dialogue.db",
    "exportFormat": "markdown"
  },
  "logging": {
    "level": "info",
    "file": "./logs/server.log"
  }
}
```

## 扩展性设计

### 插件系统

系统支持通过插件扩展功能：

1. **智能体类型插件**
   - 添加新的 AI 工具支持
   - 自定义智能体行为

2. **场景类型插件**
   - 添加新的应用场景
   - 自定义场景配置

3. **打断策略插件**
   - 自定义打断分数计算
   - 添加新的打断因素

4. **存储后端插件**
   - 支持不同的数据库
   - 自定义导出格式

```python
from abc import ABC, abstractmethod

class PluginType(str, Enum):
    AGENT = "agent"
    SCENARIO = "scenario"
    INTERRUPT_STRATEGY = "interrupt-strategy"
    STORAGE = "storage"

class PluginContext(BaseModel):
    config: dict
    logger: Any
    event_bus: Any

class Plugin(ABC):
    """插件基类"""
    
    def __init__(self, name: str, version: str, plugin_type: PluginType):
        self.name = name
        self.version = version
        self.type = plugin_type
    
    @abstractmethod
    async def initialize(self, context: PluginContext) -> None:
        """初始化插件"""
        pass
    
    @abstractmethod
    async def cleanup(self) -> None:
        """清理插件资源"""
        pass

```

## 安全考虑

1. **身份验证**
   - 智能体注册时验证身份
   - 使用 token 或证书

2. **授权控制**
   - 会话访问权限控制
   - 操作权限验证

3. **数据隔离**
   - 不同会话的数据隔离
   - 防止跨会话数据泄露

4. **输入验证**
   - 验证所有输入参数
   - 防止注入攻击

5. **速率限制**
   - 限制消息发送频率
   - 防止滥用和 DoS 攻击
