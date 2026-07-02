import { useEffect, useState } from "react";
import api from "../api/axios";

function Dashboard() {

  const [dashboard, setDashboard] = useState({
    total_subjects: 0,
    total_goals: 0,
    total_tasks: 0,
    completion_percentage: 0,
  });

  const fetchDashboard = async () => {
    try {

      const response = await api.get("dashboard/", {
        headers: {
          Authorization: `Bearer ${localStorage.getItem("access")}`,
        },
      });

      setDashboard(response.data);

    } catch (error) {
      console.log(error);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  return (
    <>
      <h1 className="text-4xl font-bold mb-8">
        Dashboard
      </h1>

      <div className="grid grid-cols-4 gap-6">

        <div className="bg-white shadow rounded-xl p-6">
          <h2 className="text-gray-500">
            Subjects
          </h2>

          <p className="text-4xl font-bold text-blue-600">
            {dashboard.total_subjects}
          </p>
        </div>

        <div className="bg-white shadow rounded-xl p-6">
          <h2 className="text-gray-500">
            Goals
          </h2>

          <p className="text-4xl font-bold text-green-600">
            {dashboard.total_goals}
          </p>
        </div>

        <div className="bg-white shadow rounded-xl p-6">
          <h2 className="text-gray-500">
            Tasks
          </h2>

          <p className="text-4xl font-bold text-red-500">
            {dashboard.total_tasks}
          </p>
        </div>

        <div className="bg-white shadow rounded-xl p-6">
          <h2 className="text-gray-500">
            Progress
          </h2>

          <p className="text-4xl font-bold text-purple-600">
            {dashboard.completion_percentage}%
          </p>
        </div>

      </div>
    </>
  );
}

export default Dashboard;