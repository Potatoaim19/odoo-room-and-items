# Kiến trúc hệ thống Odoo - FIT DNU

```mermaid
graph LR
    %% Khối Server
    subgraph Server [Odoo Server]
        BO1((nhan_su))
        BO2((phong_hop))
        BO3((quan_ly_tai_san))
        BO4((quan_ly_van_ban))
        
        BM[Base Module Distribution]
        WS[WebServices]
        RE[Report Engine]
        ORM[Object Relational Mapping]
        WE[Workflow Engine]
        DB[(PostgreSQL Database)]

        BO1 --> BM
        BO2 --> BM
        BO3 --> BM
        BO4 --> BM
        BM --> RE
        BM --> WS
        BM --> ORM
        ORM --- WE
        ORM --- DB
    end

    %% Khối Client
    subgraph Client [Odoo Client]
        UI[User Interface]
        Core[Core JS / OWL]
        W1[Forms]
        W2[Trees]
        W3[Search]
        
        UI --- Core
        Core --- W1
        Core --- W2
        Core --- W3
    end

    %% Cổng kết nối
    Gateway[RPC Gateway]

    WS --- Gateway
    Gateway --- Core

    %% Màu sắc
    style ORM fill:#ff0000,stroke:#000,color:#fff
    style Server fill:#fce4e4,stroke:#000
    style Client fill:#fce4e4,stroke:#000
```
