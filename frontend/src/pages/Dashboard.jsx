import React from "react";

function Dashboard() {
    return (
        <div>
            <h1>Examination Dashboard</h1>

            <div className="dashboard-cards">
                <div>
                    <h3>Total Examinations</h3>
                    <h2>0</h2>
                </div>

                <div>
                    <h3>Expected Candidates</h3>
                    <h2>0</h2>
                </div>

                <div>
                    <h3>Present Students</h3>
                    <h2>0</h2>
                </div>

                <div>
                    <h3>AI Alerts</h3>
                    <h2>0</h2>
                </div>
            </div>
        </div>
    );
}

export default Dashboard;