import { useState } from "react";

export function UserHeader() {
    const [username, setUsername] = useState("Test User");

    return (
        <>
            <div className="userInfo">
                <div className="userAvatar" />
                <div className="userName">{username}</div>
            </div>

            <button className="changeUserBtn">
                Change User
            </button>
        </>
    );
}