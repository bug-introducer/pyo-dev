-- =============================================================================
-- LEARN: JOINs
-- =============================================================================
-- JOINs combine rows from two or more tables based on a related column.
--
-- INNER JOIN — only rows that have a match in BOTH tables
--   SELECT a.col, b.col
--   FROM table_a a
--   INNER JOIN table_b b ON a.id = b.a_id
--
-- LEFT JOIN (LEFT OUTER JOIN) — all rows from the LEFT table,
--   matched rows from the right table, NULLs where there is no match.
--   Use when a relationship is optional (e.g. unassigned tasks).
--
-- Aliases: give tables short names to avoid repeating the full name:
--   FROM tasks t
--   INNER JOIN users u ON t.assignee_id = u.id
-- =============================================================================

-- =============================================================================
-- TODO 1: Get all tasks with their assignee's username.
--         Only include tasks that HAVE an assignee (INNER JOIN).
--         Return: task title, task status, assignee username
-- HINT:
--   SELECT t.title, t.status, u.username AS assignee
--   FROM tasks t
--   INNER JOIN users u ON t.assignee_id = u.id;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 2: Get ALL tasks, including unassigned ones.
--         For unassigned tasks, assignee should show as NULL.
--         Use LEFT JOIN so unassigned tasks are still included.
--         Return: task title, task priority, assignee username (or NULL)
-- HINT:
--   SELECT t.title, t.priority, u.username AS assignee
--   FROM tasks t
--   LEFT JOIN users u ON t.assignee_id = u.id;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 3: Get all projects with their owner's username and email.
--         Return: project name, project key, owner username, owner email
-- HINT:
--   SELECT p.name, p.key, u.username AS owner, u.email AS owner_email
--   FROM projects p
--   INNER JOIN users u ON p.owner_id = u.id;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 4: Get all tasks for project key 'API', with the reporter's username.
--         Return: task title, status, priority, reporter username
--         Filter to project key = 'API'.
-- HINT:
--   SELECT t.title, t.status, t.priority, u.username AS reporter
--   FROM tasks t
--   INNER JOIN projects p ON t.project_id = p.id
--   INNER JOIN users u ON t.reporter_id = u.id
--   WHERE p.key = 'API';
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 5: Get all comments with the author's username and the task's title.
--         Return: comment content, author username, task title, comment created_at
--         Order by created_at descending (newest first).
-- HINT:
--   SELECT c.content, u.username AS author, t.title AS task_title, c.created_at
--   FROM comments c
--   INNER JOIN users u ON c.author_id = u.id
--   INNER JOIN tasks t ON c.task_id = t.id
--   ORDER BY c.created_at DESC;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 6 (Bonus): Get a full task detail view — combining tasks, projects,
--         assignee, and reporter in one query.
--         Return: task title, status, priority, project key, assignee username,
--                 reporter username
--         Use aliases to distinguish assignee from reporter (they both join to users).
-- HINT: You need to join users twice with different aliases:
--   FROM tasks t
--   INNER JOIN projects p ON t.project_id = p.id
--   LEFT JOIN users assignee ON t.assignee_id = assignee.id
--   INNER JOIN users reporter ON t.reporter_id = reporter.id
-- =============================================================================

-- YOUR SQL HERE
