import { NavLink } from "react-router-dom";
import styles from "./Sidebar.module.css";

export function Sidebar() {
    return (
        <aside className={styles.sidebar}>
            <div className={styles.title}>AutOmation</div>

            <nav className={styles.nav}>
                <NavLink to="/calendar">Calendar</NavLink>
                <NavLink to="/tasks">Tasks</NavLink>
                <NavLink to="/meetings">Meetings</NavLink>
                <NavLink to="/working-hours">Working Hours</NavLink>
                <NavLink to="/user">User</NavLink>
            </nav>
        </aside>
    );
}