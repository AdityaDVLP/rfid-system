async function getData() {
  const res = await fetch('http://localhost:3001/api/data', {
    cache: 'no-store',
  });
  return res.json();
}

export default async function Dashboard() {
  let data = [];
  try {
    data = await getData();
  } catch (error) {
    console.error('Error fetching data:', error);
  }

  return (
    <div>
      <h1>RFID Dashboard</h1>
      <table border="1" cellPadding="8">
        <thead>
          <tr>
            <th>UID</th>
            <th>Waktu</th>
          </tr>
        </thead>
        <tbody>
          {data && data.length > 0 ? (
            data.map((d, i) => (
              <tr key={i}>
                <td>{d.uid}</td>
                <td>{d.timestamp}</td>
              </tr>
            ))
          ) : (
            <tr>
              <td colSpan="2">No data available</td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
