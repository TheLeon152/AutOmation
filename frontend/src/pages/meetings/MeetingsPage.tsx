import { MeetingCreateForm } from "../../features/meetings/components/MeetingCreateForm";
import { MeetingDeleteForm } from "../../features/meetings/components/MeetingDeleteForm";
import { MeetingEditForm } from "../../features/meetings/components/MeetingEditForm";

export function MeetingsPage() {

    return (
        <div className="meetingPage">
            <MeetingCreateForm></MeetingCreateForm>
            <MeetingDeleteForm></MeetingDeleteForm>
            <MeetingEditForm></MeetingEditForm>
        </div>
    );
}