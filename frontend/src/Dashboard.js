import React, { useEffect, useState } from "react";
import axios from "axios";

function Dashboard() {
    const [drawings, setDrawings] = useState([]);

    useEffect(() => {
        axios
            .get("http://127.0.0.1:8000/api/v1/drawings")
            .then((response) => {
                console.log("Data received:", response.data);
                setDrawings(response.data);
            })
            .catch((error) => {
                console.error("Error fetching drawings:", error);
            });
    }, []);
    return (
        <div style={{ padding: "20px" }}>
            <h2>AI Drawing Review Dashboard</h2>

            <table border="1" cellPadding="10" style={{ borderCollapse: "collapse", width: "100%" }}>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Title</th>
                        <th>Revision</th>
                        <th>OCR Preview</th>
                        <th>Metadata</th>
                    </tr>
                </thead>

                <tbody>
                    {drawings.map((drawing) => (
                        <tr key={drawing.id}>
                            <td>{drawing.id}</td>
                            <td>{drawing.title}</td>
                            <td>{drawing.revision}</td>
                            <td>{drawing.ocr_text?.substring(0, 80)}...</td>
                            <td>
                                <pre>{JSON.stringify(drawing.metadata_json, null, 2)}</pre>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

export default Dashboard;