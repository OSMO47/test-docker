import { useEffect, useState } from "react"

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer
} from "recharts"

const cardStyle = {

  background: "#1e1e1e",

  padding: 20,

  borderRadius: 20,

  width: 220,

  textAlign: "center" as const,

  border: "2px solid #333"
}

function App() {

  const [detections, setDetections] = useState<any[]>([])

  const [frame, setFrame] = useState("")

  const [fps, setFps] = useState(0)

  const [alert, setAlert] = useState(false)

  const [history, setHistory] = useState<any[]>([])

  const [totalDetections, setTotalDetections] = useState(0)

  useEffect(() => {

    const ws = new WebSocket(
      "ws://127.0.0.1:8000/ws"
    )

    ws.onmessage = (event) => {

      const data = JSON.parse(event.data)

      setDetections(data.detections)

      setFps(data.fps)

      setAlert(data.alert)

      setFrame(data.frame)

      setTotalDetections(prev =>
        prev + data.detections.length
      )

      setHistory(prev => {

        const updated = [
          ...prev,
          {
            time: prev.length,
            count: data.detections.length
          }
        ]

        return updated.slice(-20)

      })

    }

    return () => ws.close()

  }, [])

  return (

    <div
      style={{
        background: "#111",
        minHeight: "100vh",
        color: "white",
        padding: 20,
        fontFamily: "Arial"
      }}
    >

      <h1
        style={{
          fontSize: 42,
          marginBottom: 20
        }}
      >
        AI Vision Dashboard
      </h1>

      <div
        style={{
          display: "flex",
          gap: 20,
          marginBottom: 20,
          flexWrap: "wrap"
        }}
      >

        <div style={cardStyle}>

          <h2>People Count</h2>

          <h1>
            {detections.length}
          </h1>

        </div>

        <div style={cardStyle}>

          <h2>FPS</h2>

          <h1>
            {fps}
          </h1>

        </div>

        <div style={cardStyle}>

          <h2>Status</h2>

          <h1>
            {
              alert
                ? "⚠ ALERT"
                : "✅ SAFE"
            }
          </h1>

        </div>

        <div style={cardStyle}>

          <h2>Total Detections</h2>

          <h1>
            {totalDetections}
          </h1>

        </div>

      </div>

      <div
        style={{
          marginBottom: 20
        }}
      >

        <img
          src={`data:image/jpeg;base64,${frame}`}
          width="1000"
          style={{
            borderRadius: 20,
            border: "3px solid #333",
            maxWidth: "100%"
          }}
        />

      </div>

      <div
        style={{
          background: "#1e1e1e",
          padding: 20,
          borderRadius: 20,
          marginBottom: 20
        }}
      >

        <h2>
          Live Detection Graph
        </h2>

        <ResponsiveContainer
          width="100%"
          height={300}
        >

          <LineChart data={history}>

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="time" />

            <YAxis />

            <Tooltip />

            <Line
              type="monotone"
              dataKey="count"
              stroke="#00ff99"
            />

          </LineChart>

        </ResponsiveContainer>

      </div>

      <div
        style={{
          background: "#1e1e1e",
          padding: 20,
          borderRadius: 20
        }}
      >

        <h2>
          Detection List
        </h2>

        {
          detections.length === 0 && (

            <p>
              No objects detected
            </p>
          )
        }

        {
          detections.map((d, index) => (

            <div
              key={index}
              style={{
                padding: 10,
                marginBottom: 10,
                background: "#2a2a2a",
                borderRadius: 10
              }}
            >

              <p>
                <strong>ID:</strong> {d.id}
              </p>

              <p>
                <strong>Class:</strong> {d.class_id}
              </p>

              <p>
                <strong>Confidence:</strong>
                {" "}
                {
                  Number(d.confidence).toFixed(2)
                }
              </p>

            </div>
          ))
        }

      </div>

    </div>
  )
}

export default App