import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import { ToastContainer } from "react-toastify";

import App from "./App";

import "react-toastify/dist/ReactToastify.css";
import "./index.css";

ReactDOM.createRoot(
    document.getElementById("root")!
).render(

    <BrowserRouter>

        <App />

        <ToastContainer
            position="top-right"
            autoClose={5000}
            newestOnTop
            theme="dark"
        />

    </BrowserRouter>

);