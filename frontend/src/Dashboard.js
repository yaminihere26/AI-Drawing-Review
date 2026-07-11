import React, { useEffect, useState } from "react";
import axios from "axios";
import "./Dashboard.css";

function Dashboard() {
    const [drawings, setDrawings] = useState([]);
    const [search, setSearch] = useState("");

    useEffect(() => {
        fetchDrawings();
    }, []);

    const fetchDrawings = () => {
        axios
            .get("http://127.0.0.1:8000/api/v1/drawings")
            .then((response) => {
                console.log("API Response:", response.data);
                setDrawings(response.data);
            })
            .catch((error) => {
                console.error("Error fetching drawings:", error);
            });
    };

    const filteredDrawings = drawings.filter((drawing) =>
        drawing.title.toLowerCase().includes(search.toLowerCase())
    );

    return (
        <div className="dashboard">

            {/* Header */}
            <div className="header">
                <h1>AI Drawing Review Dashboard</h1>
                <p>OCR & Metadata Extraction Management System</p>
            </div>

            {/* Summary Cards */}
            <div className="cards">

                <div className="card">
                    <h3>Total Drawings</h3>
                    <h2>{drawings.length}</h2>
                </div>

                <div className="card">
                    <h3>OCR Processed</h3>
                    <h2>{drawings.filter((d) => d.ocr_text).length}</h2>
                </div>

                <div className="card">
                    <h3>Metadata Extracted</h3>
                    <h2>{drawings.filter((d) => d.metadata_json).length}</h2>
                </div>

            </div>

            {/* Search Box */}
            <div className="search-box">
                <input
                    type="text"
                    placeholder="Search by file name..."
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                />
            </div>

            {/* Table */}
            <div className="table-container">
                <table>

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>File Name</th>
                            <th>Revision</th>
                            <th>OCR Preview</th>
                            <th>Metadata</th>
                            <th>Status</th>
                        </tr>
                    </thead>

                    <tbody>

                        {filteredDrawings.length > 0 ? (

                            filteredDrawings.map((drawing) => (

                                <tr key={drawing.id}>

                                    <td>{drawing.id}</td>

                                    <td>{drawing.title}</td>

                                    <td>{drawing.revision}</td>

                                    <td className="ocr-preview">
                                        {drawing.ocr_text
                                            ? drawing.ocr_text.substring(0, 100) + "..."
                                            : "No OCR Text"}
                                    </td>

                                    <td>

                                        <div className="metadata">

                                            <p>
                                                <strong>Drawing No:</strong>{" "}
                                                {drawing.metadata_json?.drawing_number}
                                            </p>

                                            <p>
                                                <strong>Revision:</strong>{" "}
                                                {drawing.metadata_json?.revision}
                                            </p>

                                            <p>
                                                <strong>Date:</strong>{" "}
                                                {drawing.metadata_json?.date}
                                            </p>

                                        </div>

                                    </td>

                                    <td>
                                        <span className="status success">
                                            ✔ Processed
                                        </span>
                                    </td>

                                </tr>

                            ))

                        ) : (

                            <tr>
                                <td colSpan="6" style={{ textAlign: "center", padding: "20px" }}>
                                    No drawings found.
                                </td>
                            </tr>

                        )}

                    </tbody>

                </table>
            </div>

        </div>
    );
}

export default Dashboard;