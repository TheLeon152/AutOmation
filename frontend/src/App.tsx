import './App.css'
import { Sidebar } from './shared/components/sidebar/Sidebar'
import { Outlet } from "react-router-dom";

function App() {

  return (
    <>
      <div className="app">
        <Sidebar />
        <main className="content">
          <Outlet />
        </main>
      </div>
    </>
  )
}

export default App
