import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <div className="w-64 bg-blue-700 text-white p-6">

      <h1 className="text-2xl font-bold mb-10">
        StudyPilot AI
      </h1>

      <nav className="space-y-4">

        <Link className="block hover:text-yellow-300" to="/dashboard">
          Dashboard
        </Link>

        <Link className="block hover:text-yellow-300" to="/subjects">
          Subjects
        </Link>

        <Link className="block hover:text-yellow-300" to="/goals">
          Goals
        </Link>

        <Link className="block hover:text-yellow-300" to="/tasks">
          Tasks
        </Link>

        <Link className="block hover:text-yellow-300" to="/planner">
          AI Planner
        </Link>

      </nav>

    </div>
  );
}

export default Sidebar;