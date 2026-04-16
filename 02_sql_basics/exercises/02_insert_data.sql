-- =============================================================================
-- LEARN: Inserting Data
-- =============================================================================
-- INSERT INTO adds rows to a table.
--
-- Basic syntax:
--   INSERT INTO table_name (col1, col2, col3)
--   VALUES (val1, val2, val3);
--
-- Rules:
--   - Columns with DEFAULT do not need to be listed (e.g. created_at)
--   - Columns with NOT NULL must be provided
--   - Foreign key values must reference an existing row in the other table
--   - Insert parent rows BEFORE child rows (users before projects, etc.)
-- =============================================================================

-- =============================================================================
-- SECTION 1: Insert Users
-- An example is provided. Add two more users yourself.
-- =============================================================================

-- Example (already done):
INSERT INTO users (username, email, password_hash)
VALUES ('alice', 'alice@example.com', 'hashed_password_alice_001');

-- TODO 1: Insert a second user: bob, bob@example.com
-- HINT: INSERT INTO users (username, email, password_hash)
--       VALUES ('bob', 'bob@example.com', 'hashed_password_bob_002');

-- YOUR SQL HERE


-- TODO 2: Insert a third user: carol, carol@example.com
-- HINT: Same pattern as above.

-- YOUR SQL HERE


-- =============================================================================
-- SECTION 2: Insert Projects
-- =============================================================================

-- Example (already done):
INSERT INTO projects (name, key, description, owner_id)
VALUES ('Backend API', 'API', 'Core REST API for the task manager', 1);

-- TODO 3: Insert a second project: name="Mobile App", key="APP",
--         description="iOS and Android app", owner_id=2 (bob)
-- HINT: Same pattern as above. Make sure user id 2 exists first!

-- YOUR SQL HERE


-- =============================================================================
-- SECTION 3: Insert Tasks
-- =============================================================================

-- Example (already done):
INSERT INTO tasks (title, description, status, priority, project_id, assignee_id, reporter_id)
VALUES (
    'Set up database schema',
    'Create all tables with correct constraints and foreign keys',
    'DONE', 'HIGH',
    1,   -- project_id: API project
    1,   -- assignee_id: alice
    1    -- reporter_id: alice (she reported her own task)
);

-- TODO 4: Insert a task: "Build authentication endpoints"
--         status=IN_PROGRESS, priority=HIGH, project_id=1, assignee=bob(2), reporter=alice(1)
-- HINT: Copy the INSERT above and change the values.

-- YOUR SQL HERE


-- TODO 5: Insert a task: "Write unit tests for auth"
--         status=TODO, priority=MEDIUM, project_id=1, assignee=alice(1), reporter=bob(2)

-- YOUR SQL HERE


-- TODO 6: Insert a task: "Design app onboarding flow"
--         status=IN_REVIEW, priority=LOW, project_id=2 (APP), assignee=carol(3), reporter=bob(2)

-- YOUR SQL HERE


-- TODO 7: Insert a task: "Fix crash on empty form submit"
--         status=TODO, priority=CRITICAL, project_id=2 (APP), assignee=NULL (unassigned), reporter=carol(3)
-- HINT: Use NULL for assignee_id

-- YOUR SQL HERE


-- TODO 8: Insert one more task of your choice.

-- YOUR SQL HERE


-- =============================================================================
-- SECTION 4: Insert Comments
-- =============================================================================

-- Example (already done):
INSERT INTO comments (content, task_id, author_id)
VALUES ('Schema looks good! I added indexes on foreign key columns.', 1, 2);

-- TODO 9: Add a comment on task 2 from alice (author_id=1)
-- HINT: INSERT INTO comments (content, task_id, author_id)
--       VALUES ('I started on the JWT implementation.', 2, 1);

-- YOUR SQL HERE


-- TODO 10: Add two more comments on any tasks you like.

-- YOUR SQL HERE


-- Verify your data:
-- SELECT * FROM users;
-- SELECT * FROM projects;
-- SELECT * FROM tasks;
-- SELECT * FROM comments;
