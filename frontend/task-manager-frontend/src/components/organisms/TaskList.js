import { useState, useEffect } from "react";
import API from "../../services/api";
import Button from "../atoms/Button";

function TaskList() {
  const [tasks, setTasks] = useState([]);
  const [editingId, setEditingId] = useState(null);
  const [searchDate, setSearchDate] = useState("");
  const [isSearching, setIsSearching] = useState(false);
  const [editForm, setEditForm] = useState({
    title: "",
    description: "",
    task_date: "",
    priority: 1,
  });

  const normalizeTasks = (payload) => {
    if (Array.isArray(payload)) {
      return payload;
    }

    if (payload && Array.isArray(payload.data)) {
      return payload.data;
    }

    return [];
  };

  // Fetch all tasks
  const fetchTasks = async () => {
    try {
      const response = await API.get("/tasks");
      setTasks(normalizeTasks(response.data));
      setIsSearching(false);
    } catch (error) {
      console.error("Error fetching tasks:", error);
      alert("Failed to fetch tasks");
    }
  };

  // Search tasks by date
  const searchByDate = async () => {
    if (!searchDate) {
      alert("Please select a date to search");
      return;
    }

    try {
      const response = await API.get(`/tasks/date/${searchDate}`);
      setTasks(normalizeTasks(response.data));
      setIsSearching(true);
    } catch (error) {
      console.error("Error searching tasks:", error);
      alert("Failed to search tasks");
    }
  };

  // Clear search and show all tasks
  const clearSearch = () => {
    setSearchDate("");
    fetchTasks();
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  // Delete task
  const deleteTask = async (id) => {
    if (window.confirm("Are you sure you want to delete this task?")) {
      try {
        await API.delete(`/tasks/${id}`);
        alert("Task deleted successfully");
        fetchTasks();
      } catch (error) {
        console.error("Error deleting task:", error);
        alert("Failed to delete task");
      }
    }
  };

  // Start editing
  const startEdit = (task) => {
    setEditingId(task.id);
    setEditForm({
      title: task.title,
      description: task.description || "",
      task_date: task.task_date || "",
      priority: task.priority,
    });
  };

  // Cancel editing
  const cancelEdit = () => {
    setEditingId(null);
    setEditForm({ title: "", description: "", task_date: "", priority: 1 });
  };

  // Update task
  const updateTask = async (id) => {
    try {
      await API.put(`/tasks/${id}`, editForm);
      alert("Task updated successfully");
      setEditingId(null);
      fetchTasks();
    } catch (error) {
      console.error("Error updating task:", error);
      alert("Failed to update task");
    }
  };

  const getPriorityLabel = (priority) => {
    switch (parseInt(priority)) {
      case 1:
        return "Low";
      case 2:
        return "Medium";
      case 3:
        return "High";
      default:
        return "Low";
    }
  };

  return (
    <div style={{ marginTop: "20px" }}>
      <h2>Task List</h2>

      {/* Search by Date Section */}
      <div
        style={{
          marginBottom: "20px",
          padding: "15px",
          border: "1px solid #ddd",
          borderRadius: "5px",
          backgroundColor: "#f9f9f9",
        }}
      >
        <h3 style={{ marginTop: 0 }}>Search by Date</h3>
        <div style={{ display: "flex", gap: "10px", alignItems: "center" }}>
          <input
            type="date"
            value={searchDate}
            onChange={(e) => setSearchDate(e.target.value)}
            style={{ padding: "5px" }}
          />
          <Button text="Search" onClick={searchByDate} />
          {isSearching && (
            <Button text="Show All Tasks" onClick={clearSearch} />
          )}
        </div>
        {isSearching && (
          <p style={{ marginTop: "10px", color: "#666" }}>
            Showing tasks for: {searchDate}
          </p>
        )}
      </div>

      {tasks.length === 0 ? (
        <p>No tasks found. Add a task to get started!</p>
      ) : (
        <div>
          {tasks.map((task) => (
            <div
              key={task.id}
              style={{
                border: "1px solid #ccc",
                padding: "15px",
                marginBottom: "10px",
                borderRadius: "5px",
              }}
            >
              {editingId === task.id ? (
                // Edit Mode
                <div>
                  <input
                    value={editForm.title}
                    onChange={(e) =>
                      setEditForm({ ...editForm, title: e.target.value })
                    }
                    placeholder="Title"
                    style={{ marginRight: "10px", marginBottom: "10px" }}
                  />
                  <input
                    value={editForm.description}
                    onChange={(e) =>
                      setEditForm({ ...editForm, description: e.target.value })
                    }
                    placeholder="Description"
                    style={{ marginRight: "10px", marginBottom: "10px" }}
                  />
                  <input
                    type="date"
                    value={editForm.task_date}
                    onChange={(e) =>
                      setEditForm({ ...editForm, task_date: e.target.value })
                    }
                    style={{ marginRight: "10px", marginBottom: "10px" }}
                  />
                  <select
                    value={editForm.priority}
                    onChange={(e) =>
                      setEditForm({
                        ...editForm,
                        priority: parseInt(e.target.value),
                      })
                    }
                    style={{ marginRight: "10px", marginBottom: "10px" }}
                  >
                    <option value="1">Low</option>
                    <option value="2">Medium</option>
                    <option value="3">High</option>
                  </select>
                  <br />
                  <Button text="Save" onClick={() => updateTask(task.id)} />
                  <Button text="Cancel" onClick={cancelEdit} />
                </div>
              ) : (
                // View Mode
                <div>
                  <h3>{task.title}</h3>
                  <p>{task.description}</p>
                  <p>Date: {task.task_date || "Not set"}</p>
                  <p>Priority: {getPriorityLabel(task.priority)}</p>
                  <Button text="Edit" onClick={() => startEdit(task)} />
                  <Button text="Delete" onClick={() => deleteTask(task.id)} />
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default TaskList;
