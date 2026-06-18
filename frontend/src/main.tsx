import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.tsx'

import { createBrowserRouter, RouterProvider } from "react-router-dom";
import { CalendarPage } from './pages/calender/CalenderPage.tsx';
import { TasksPage } from './pages/tasks/TasksPage.tsx';
import { UserPage } from './pages/user/UserPage.tsx';
import { MeetingsPage } from './pages/meetings/MeetingsPage.tsx';
import { WorkingHoursPage } from './pages/working-hours/WorkinghoursPage.tsx';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import React from 'react';
import { queryClient } from './shared/queryClient.tsx';

/* createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <AppRouter />
  </StrictMode>,
) */

createRoot(document.getElementById('root')!).render(
    <React.StrictMode>
        <QueryClientProvider client={queryClient}>
            <AppRouter />
        </QueryClientProvider>
    </React.StrictMode>
);



const router = createBrowserRouter([
    {
        path: "/",
        element: <App />,
        children: [
            {
                path: "calendar",
                element: <CalendarPage />,
            },
            {
                path: "tasks",
                element: <TasksPage />,
            },
            {
                path: "user",
                element: <UserPage />,
            },
            {
                path: "meetings",
                element: <MeetingsPage />,
            },
            {
              path: "working-hours",
              element: <WorkingHoursPage />,
            }
        ],
    },
]);

export function AppRouter() {
    return <RouterProvider router={router} />;
}
