function Home() {
  return (
    <div
      style={{
        minHeight: "100vh",
        background: "#05070B",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        flexDirection: "column",
        color: "white",
      }}
    >
      <h1
        style={{
          color: "#E10600",
          fontSize: "60px",
          fontWeight: "bold",
        }}
      >
        F1 Analytics
      </h1>

      <p>Formula One Analytics Dashboard</p>
    </div>
  );
}

export default Home;