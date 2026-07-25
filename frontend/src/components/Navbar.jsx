import { Link, useNavigate } from "react-router-dom";

function Navbar({ role }) {

    const navigate = useNavigate();


    const logout = () => {

        // Remove JWT token
        localStorage.removeItem("token");
        localStorage.removeItem("role");

        // Redirect to login
        navigate("/");

    };


    return (

        <nav className="bg-blue-900 text-white px-6 py-4 flex justify-between items-center">

            {/* System Name */}
            <div className="text-xl font-bold">
                Secure Banking System
            </div>


            {/* Navigation Links */}

            <div className="flex gap-6">


                {/* Customer Navbar */}

                {role === "customer" && (

                    <>
                        <Link 
                            to="/customer/dashboard"
                            className="hover:text-gray-300"
                        >
                            Home
                        </Link>


                        <Link
                            to="/customer/accounts"
                            className="hover:text-gray-300"
                        >
                            Accounts
                        </Link>


                        <Link
                            to="/customer/transactions"
                            className="hover:text-gray-300"
                        >
                            Transactions
                        </Link>


                        <Link
                            to="/customer/cards"
                            className="hover:text-gray-300"
                        >
                            Cards
                        </Link>

                    </>

                )}



                {/* Admin Navbar */}

                {role === "admin" && (

                    <>

                        <Link
                            to="/admin/dashboard"
                            className="hover:text-gray-300"
                        >
                            Dashboard
                        </Link>


                        <Link
                            to="/admin/users"
                            className="hover:text-gray-300"
                        >
                            Users
                        </Link>


                        <Link
                            to="/admin/accounts"
                            className="hover:text-gray-300"
                        >
                            Accounts
                        </Link>


                        <Link
                            to="/admin/transactions"
                            className="hover:text-gray-300"
                        >
                            Transactions
                        </Link>


                        <Link
                            to="/admin/fraud"
                            className="hover:text-gray-300"
                        >
                            Fraud Alerts
                        </Link>


                        <Link
                            to="/admin/logs"
                            className="hover:text-gray-300"
                        >
                            Security Logs
                        </Link>

                    </>

                )}



            </div>



            {/* Logout Button */}

            <button
                onClick={logout}
                className="bg-red-600 px-4 py-2 rounded hover:bg-red-700"
            >

                Logout

            </button>


        </nav>

    );

}


export default Navbar;