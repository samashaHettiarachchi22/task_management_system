import { useState } from "react";
import TaskForm from "../molecules/TaskForm";
import TaskList from "../organisms/TaskList";

function TaskPage() {
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleTaskCreated = () => {
    // Trigger a refresh by updating state
    setRefreshTrigger((prev) => prev + 1);
  };

  return (
    <div style={{ padding: "20px", maxWidth: "800px", margin: "0 auto" }}>
      <h1>Task Manager</h1>
      <TaskForm onTaskCreated={handleTaskCreated} />
      <TaskList key={refreshTrigger} />
    </div>
  );
}

export default TaskPage;
