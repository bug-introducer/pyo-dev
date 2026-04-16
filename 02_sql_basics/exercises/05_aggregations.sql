-- =============================================================================
-- LEARN: Aggregations
-- =============================================================================
-- Aggregate functions compute a single result from a set of rows:
--   COUNT(*)        — count all rows
--   COUNT(column)   — count non-NULL values in column
--   SUM(column)     — total
--   AVG(column)     — average
--   MIN / MAX       — smallest / largest value
--
-- GROUP BY groups rows with the same value into a summary row.
-- HAVING filters AFTER grouping (like WHERE but for aggregate results).
--
-- Order of clauses in a SELECT statement:
--   SELECT → FROM → JOIN → WHERE → GROUP BY → HAVING → ORDER BY
--
-- Subqueries: a SELECT inside another SELECT, used when you need
--   the result of one query to drive another.
-- =============================================================================

-- =============================================================================
-- TODO 1: Count the total number of tasks in the database.
-- HINT: SELECT COUNT(*) AS total_tasks FROM tasks;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 2: Count the number of tasks grouped by status.
--         Return: status, task_count
--         Order by task_count descending.
-- HINT:
--   SELECT status, COUNT(*) AS task_count
--   FROM tasks
--   GROUP BY status
--   ORDER BY task_count DESC;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 3: Count tasks per project.
--         Return: project name, project key, task count
--         Join with projects table to get the name.
--         Order by task count descending.
-- HINT:
--   SELECT p.name, p.key, COUNT(t.id) AS task_count
--   FROM projects p
--   LEFT JOIN tasks t ON p.id = t.project_id
--   GROUP BY p.id, p.name, p.key
--   ORDER BY task_count DESC;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 4: Find projects with more than 2 tasks.
--         Use HAVING to filter after grouping.
--         Return: project name, task count
-- HINT:
--   SELECT p.name, COUNT(t.id) AS task_count
--   FROM projects p
--   LEFT JOIN tasks t ON p.id = t.project_id
--   GROUP BY p.id, p.name
--   HAVING COUNT(t.id) > 2;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 5: Count open tasks (status != 'DONE') per user (assignee).
--         Only include users who have at least 1 open task.
--         Return: username, open_task_count
--         Order by open_task_count descending.
-- HINT:
--   SELECT u.username, COUNT(t.id) AS open_task_count
--   FROM users u
--   INNER JOIN tasks t ON u.id = t.assignee_id
--   WHERE t.status <> 'DONE'
--   GROUP BY u.id, u.username
--   HAVING COUNT(t.id) >= 1
--   ORDER BY open_task_count DESC;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 6: Count tasks grouped by both project AND status.
--         Return: project key, status, task count
--         This gives you a breakdown like a Kanban board summary.
-- HINT:
--   SELECT p.key AS project_key, t.status, COUNT(*) AS task_count
--   FROM tasks t
--   INNER JOIN projects p ON t.project_id = p.id
--   GROUP BY p.key, t.status
--   ORDER BY p.key, t.status;
-- =============================================================================

-- YOUR SQL HERE


-- =============================================================================
-- TODO 7 (Bonus): Using a subquery, find the user(s) with the most tasks assigned.
--         Step 1: subquery counts tasks per user
--         Step 2: outer query finds the user(s) where count equals the max
-- HINT:
--   SELECT u.username, COUNT(t.id) AS task_count
--   FROM users u
--   INNER JOIN tasks t ON u.id = t.assignee_id
--   GROUP BY u.id, u.username
--   HAVING COUNT(t.id) = (
--       SELECT MAX(cnt) FROM (
--           SELECT COUNT(id) AS cnt FROM tasks
--           WHERE assignee_id IS NOT NULL
--           GROUP BY assignee_id
--       ) AS counts
--   );
-- =============================================================================

-- YOUR SQL HERE
