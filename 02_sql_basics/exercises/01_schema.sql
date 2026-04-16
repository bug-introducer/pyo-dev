-- =============================================================================
-- LEARN: Database Schema Design
-- =============================================================================
-- A schema defines the structure of your database — which tables exist,
-- which columns each table has, and the rules (constraints) for data.
--
-- Key concepts:
--   PRIMARY KEY    — uniquely identifies each row
--   IDENTITY(1,1)  — SQL Server auto-increment (SQLite: AUTOINCREMENT)
--   NOT NULL       — the column must have a value
--   UNIQUE         — no two rows can have the same value in this column
--   DEFAULT        — value used when no value is provided
--   FOREIGN KEY    — links a column in this table to a primary key in another
--   CHECK          — enforces a condition on values in the column
--
-- Order matters: create tables with no dependencies first, then tables
-- that reference them with foreign keys.
-- =============================================================================

-- Drop tables in reverse dependency order (so you can re-run this script cleanly)
-- Uncomment these lines if you want to reset and recreate:
-- DROP TABLE IF EXISTS comments;
-- DROP TABLE IF EXISTS tasks;
-- DROP TABLE IF EXISTS projects;
-- DROP TABLE IF EXISTS users;


-- =============================================================================
-- TODO 1: Create the 'users' table
-- HINT: Columns needed:
--   id            INT IDENTITY(1,1) PRIMARY KEY
--   username      VARCHAR(50) NOT NULL UNIQUE
--   email         VARCHAR(100) NOT NULL UNIQUE
--   password_hash VARCHAR(255) NOT NULL
--   created_at    DATETIME DEFAULT GETDATE()
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 2: Create the 'projects' table
-- HINT: Columns needed:
--   id          INT IDENTITY(1,1) PRIMARY KEY
--   name        VARCHAR(100) NOT NULL
--   key         VARCHAR(10) NOT NULL UNIQUE    -- short project code, e.g. "PROJ"
--   description TEXT (or VARCHAR(MAX))
--   owner_id    INT NOT NULL
--               FOREIGN KEY REFERENCES users(id)
--   created_at  DATETIME DEFAULT GETDATE()
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 3: Create the 'tasks' table
-- HINT: Columns needed:
--   id           INT IDENTITY(1,1) PRIMARY KEY
--   title        VARCHAR(255) NOT NULL
--   description  TEXT (or VARCHAR(MAX))
--   status       VARCHAR(20) NOT NULL DEFAULT 'TODO'
--                CHECK (status IN ('TODO', 'IN_PROGRESS', 'IN_REVIEW', 'DONE'))
--   priority     VARCHAR(10) NOT NULL DEFAULT 'MEDIUM'
--                CHECK (priority IN ('LOW', 'MEDIUM', 'HIGH', 'CRITICAL'))
--   project_id   INT NOT NULL FOREIGN KEY REFERENCES projects(id)
--   assignee_id  INT FOREIGN KEY REFERENCES users(id)   -- nullable: unassigned tasks
--   reporter_id  INT NOT NULL FOREIGN KEY REFERENCES users(id)
--   created_at   DATETIME DEFAULT GETDATE()
--   updated_at   DATETIME DEFAULT GETDATE()
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 4: Create the 'comments' table
-- HINT: Columns needed:
--   id         INT IDENTITY(1,1) PRIMARY KEY
--   content    TEXT (or VARCHAR(MAX)) NOT NULL
--   task_id    INT NOT NULL FOREIGN KEY REFERENCES tasks(id)
--   author_id  INT NOT NULL FOREIGN KEY REFERENCES users(id)
--   created_at DATETIME DEFAULT GETDATE()
-- =============================================================================

-- YOUR SQL HERE


-- Verify: after running, these should return empty tables (no error = schema is correct)
-- SELECT * FROM users;
-- SELECT * FROM projects;
-- SELECT * FROM tasks;
-- SELECT * FROM comments;
