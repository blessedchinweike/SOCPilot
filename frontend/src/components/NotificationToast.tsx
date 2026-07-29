interface Props {

    title: string;

    message: string;

}

function NotificationToast({

    title,

    message,

}: Props) {

    return (

        <div
            style={{
                position: "fixed",
                top: "25px",
                right: "25px",
                width: "340px",
                background: "#1e293b",
                border: "1px solid #2563eb",
                borderRadius: "12px",
                padding: "18px",
                color: "white",
                boxShadow: "0 8px 30px rgba(0,0,0,.4)",
                zIndex: 9999,
            }}
        >

            <h3
                style={{
                    margin: 0,
                }}
            >

                🚨 {title}

            </h3>

            <p
                style={{
                    marginTop: "10px",
                    color: "#cbd5e1",
                }}
            >

                {message}

            </p>

        </div>

    );

}

export default NotificationToast;
