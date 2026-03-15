import { useState } from "react";
import API from "../../services/api";
import Button from "../atoms/Button";
import Input from "../atoms/Input";

function TaskForm({ onTaskCreated }) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [date, setDate] = useState("");
  const [priority, setPriority] = useState(1);

  const createTask = async () => {
    if (!title.trim()) {
      alert("Title is required");
      return;
    }

    try {
      await API.post("/tasks", {
        title,
        description,
        task_date: date || null,
        priority: parseInt(priority),
      });

      alert("Task Created Successfully");

      // Clear form
      setTitle("");
      setDescription("");
      setDate("");
      setPriority(1);

      // Notify parent component to refresh
      if (onTaskCreated) {
        onTaskCreated();
      }
    } catch (error) {
      console.error("Error creating task:", error);
      alert("Failed to create task");
    }
  };

  return (
    <div
      style={{
        marginBottom: "20px",
        padding: "15px",
        border: "1px solid #ddd",
        borderRadius: "5px",
      }}
    >
      <h2>Add New Task</h2>

      <div style={{ marginBottom: "10px" }}>
        <Input
          value={title}
          placeholder="Title"
          onChange={(e) => setTitle(e.target.value)}
        />
      </div>

      <div style={{ marginBottom: "10px" }}>
        <Input
          value={description}
          placeholder="Description"
          onChange={(e) => setDescription(e.target.value)}
        />
      </div>

      <div style={{ marginBottom: "10px" }}>
        <input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
        />
      </div>

      <div style={{ marginBottom: "10px" }}>
        <select value={priority} onChange={(e) => setPriority(e.target.value)}>
          <option value="1">Low</option>
          <option value="2">Medium</option>
          <option value="3">High</option>
        </select>
      </div>

      <Button text="Add Task" onClick={createTask} />
    </div>
  );
}

export default TaskForm;
