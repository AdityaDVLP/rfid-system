export const metadata = {
  title: 'RFID Dashboard',
  description: 'Monitoring RFID System',
};

export default function RootLayout({ children }) {
  return (
    <html lang="id">
      <body style={{ padding: 20, fontFamily: 'sans-serif' }}>
        {children}
      </body>
    </html>
  );
}
