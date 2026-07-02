import { useEffect, useState } from "react";
import api from "../api/axios";

function Subjects() {
  const [subjects, setSubjects] = useState([]);

  const [name, setName] = useState("");
  const [description, setDescription] = useState("");

  useEffect(() => {
    fetchSubjects();
  }, []);

  const fetchSubjects = async () => {
    try {
      const response = await api.get("subjects/", {
        headers: {
          Authorization: `Bearer ${localStorage.getItem("access")}`,
        },
      });

      setSubjects(response.data);
    } catch (error) {
      console.log(error);
    }
  };

  const addSubject = async () => {
    try {
      await api.post(
        "subjects/",
        {
          name,
          description,
        },
        {
          headers: {
            Authorization: `Bearer ${localStorage.getItem("access")}`,
          },
        }
      );

      alert("Subject Added Successfully!");

      setName("");
      setDescription("");

      fetchSubjects();
    } catch (error) {
      console.log(error);
      alert("Failed to add subject");
    }
  };

  return (
    <div className="p-8">

      {/* Header */}
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">
          Subjects
        </h1>

        <button className="bg-blue-600 text-white px-5 py-2 rounded-lg">
          Add Subject
        </button>
      </div>

      {/* Add Subject Form */}
      <div className="bg-white shadow rounded-lg p-5 mb-6">

        <input
          type="text"
          placeholder="Subject Name"
          className="border p-3 w-full mb-3 rounded"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <textarea
          placeholder="Description"
          className="border p-3 w-full mb-3 rounded"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />

        <button
          onClick={addSubject}
          className="bg-green-600 text-white px-5 py-2 rounded"
        >
          Save Subject
        </button>

      </div>

      {/* Subject List */}
      {subjects.map((subject) => (
        <div
          key={subject.id}
          className="bg-white shadow rounded-lg p-5 mb-4"
        >
          <h2 className="text-xl font-semibold">
            {subject.name}
          </h2>

          <p className="text-gray-500">
            {subject.description}
          </p>
        </div>
      ))}

    </div>
  );
}

export default Subjects;