import React, { useEffect, useState } from "react";

function App() {

  const [signals, setSignals] = useState([]);

  useEffect(() => {

    const socket = new WebSocket("ws://127.0.0.1:8000/ws/arbitrage");

    socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      setSignals(data);
    };

  }, []);

  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>

      <h1>NSE vs BSE Arbitrage Opportunities</h1>

      <table border="1" cellPadding="10">

        <thead>
          <tr>
            <th>Stock</th>
            <th>Buy Exchange</th>
            <th>Sell Exchange</th>
            <th>Spread</th>
          </tr>
        </thead>

        <tbody>

          {signals.map((s, i) => (
            <tr key={i}>
              <td>{s.symbol}</td>
              <td>{s.buy}</td>
              <td>{s.sell}</td>
              <td>{Number(s.spread).toFixed(2)}</td>
            </tr>
          ))}

        </tbody>

      </table>

    </div>
  );
}

export default App;