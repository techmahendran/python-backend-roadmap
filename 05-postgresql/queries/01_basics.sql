CREATE TABLE IF NOT EXISTS tasks (
    id BIGSERIAL PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO tasks (title, description)
VALUES ('Learn PostgreSQL', 'Practice SQL CRUD');

SELECT id, title, completed FROM tasks ORDER BY id DESC;

UPDATE tasks SET completed = TRUE WHERE id = 1;

DELETE FROM tasks WHERE id = 1;

CREATE INDEX IF NOT EXISTS idx_tasks_completed ON tasks(completed);
