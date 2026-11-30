import React, { useState } from "react";
import axios from "axios";

export default function App() {
    const [pin, setPin] = useState("");
    const [response, setResponse] = useState(null);

    const handlePinChange = (e) => {
        setPin(e.target.value);
    };

    const handleSubmit = async () => {
        try {
            const res = await axios.post("http://127.0.0.1:5000/validate_pin", {
                pin: pin,
                building: 'library',
            });
            setResponse(res.data);
        } catch (error) {
            console.error("Error validating PIN:", error);
            setResponse({ message: "Error validating PIN", status: "failure" });
        }
    };

    return (
        <div style={{
            display: "flex",
            flexDirection: "column",
            justifyContent: "center",
            alignItems: "center",
            height: "100vh",
            textAlign: "center",
            padding: "20px"
        }}>
            <h1 style={{ color: "white", fontSize: "5rem" }}>PIN Verification</h1>
            <div style={{ marginBottom: "20px", display: "flex", justifyContent: "center", alignItems: "center" }}>
                <input
                    type="text"
                    value={pin}
                    onChange={handlePinChange}
                    placeholder="Enter the PIN"
                    style={{
                        fontSize: "4rem",
                        padding: "2rem",
                        width: "30rem",
                        borderRadius: "1rem",
                        border: "1px solid #ccc"
                    }}
                />
                <button
                    onClick={handleSubmit}
                    style={{
                        fontSize: "4rem",
                        padding: "2rem 4rem",
                        marginLeft: "10px",
                        borderRadius: "1rem",
                        border: "none",
                        backgroundColor: "#4CAF50",
                        color: "white"
                    }}
                >
                    Submit
                </button>
            </div>
            {response && (
                <div style={{ marginTop: "20px", fontSize: "4rem", color: "white" }}>
                    {response.message}
                </div>
            )}
        </div>
    );
}
