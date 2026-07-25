// import { useEffect, useState } from "react";
// import { Link } from "react-router-dom";
// import CustomerNavbar from "../components/CustomerNavbar";
// import { getCustomerProfile } from "../services/customerService";

// function CustomerDashboard() {
//   const [profile, setProfile] = useState(null);

//   useEffect(() => {
//     const loadProfile = async () => {
//       try {
//         const response = await getCustomerProfile();
//         setProfile(response.data);
//       } catch (error) {
//         console.error(error);
//       }
//     };

//     loadProfile();
//   }, []);

//   return (
//     <div className="min-h-screen bg-slate-950 text-slate-100">
//       <CustomerNavbar />
//       <div className="mx-auto flex max-w-6xl flex-col gap-6 px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">
//           <h1 className="text-3xl font-semibold">Welcome Customer</h1>
//           <p className="mt-2 text-slate-300">Secure access to your account, cards, and transactions.</p>
//           <div className="mt-6 flex flex-wrap gap-3">
//             <Link to="/customer/accounts" className="rounded-lg bg-cyan-600 px-4 py-2 font-semibold hover:bg-cyan-700">Open Accounts</Link>
//             <Link to="/customer/cards" className="rounded-lg bg-cyan-600 px-4 py-2 font-semibold hover:bg-cyan-700">Manage Cards</Link>
//             <Link to="/customer/transactions" className="rounded-lg bg-cyan-600 px-4 py-2 font-semibold hover:bg-cyan-700">View Transactions</Link>
//           </div>
//           <div className="mt-6 grid gap-4 md:grid-cols-3">
//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//               <p className="text-sm text-slate-400">Username</p>
//               <p className="mt-1 text-xl font-semibold">{profile?.username || "Loading..."}</p>
//             </div>
//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//               <p className="text-sm text-slate-400">Email</p>
//               <p className="mt-1 text-xl font-semibold">{profile?.email || "Loading..."}</p>
//             </div>
//             <div className="rounded-xl border border-slate-700 bg-slate-800 p-4">
//               <p className="text-sm text-slate-400">Account Balance</p>
//               <p className="mt-1 text-xl font-semibold">{profile?.balance ?? "Loading..."}</p>
//             </div>
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default CustomerDashboard;
import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import CustomerNavbar from "../components/CustomerNavbar";
import { getCustomerProfile } from "../services/customerService";

import backgroundVideo from "../assets/video1.mp4";


gsap.registerPlugin(ScrollTrigger);



function CustomerDashboard() {


  const dashboardRef = useRef();


  const [profile, setProfile] = useState(null);
  const [error, setError] = useState("");



  useEffect(() => {


    const loadProfile = async () => {


      try {


        const response = await getCustomerProfile();


        console.log(
          "PROFILE RESPONSE:",
          response.data
        );


        setProfile(response.data);



      } catch (error) {


        console.error(
          "PROFILE ERROR:",
          error
        );


        setError(
          "Unable to load customer profile"
        );


      }


    };


    loadProfile();



  }, []);






  useEffect(() => {


    gsap.fromTo(
      dashboardRef.current,

      {
        opacity: 0,
        y: 80,
        scale: 0.95
      },

      {

        opacity: 1,
        y: 0,
        scale: 1,

        duration: 1.2,

        ease:
          "power3.out",

        scrollTrigger: {

          trigger:
            dashboardRef.current,

          start:
            "top 80%"

        }

      }

    );


  }, []);






  return (


    <div
      className="
      relative
      min-h-screen
      overflow-hidden
      text-white
      "
    >



      {/* BACKGROUND VIDEO */}


      <video

        autoPlay
        muted
        loop

        className="
        absolute
        inset-0
        h-full
        w-full
        object-cover
        "

      >

        <source
          src={backgroundVideo}
          type="video/mp4"
        />

      </video>





      {/* DARK OVERLAY */}


      <div
        className="
        absolute
        inset-0
        bg-black/70
        "
      />








      <div
        className="
        relative
        z-10
        "
      >



        <CustomerNavbar />





        <section
          ref={dashboardRef}

          className="
          mx-auto
          flex
          min-h-[90vh]
          max-w-7xl
          items-center
          px-6
          py-16
          "
        >





          <div
            className="
            grid
            w-full
            gap-12
            lg:grid-cols-2
            "
          >








            {/* LEFT SIDE */}


            <div
              className="
              flex
              flex-col
              justify-center
              "
            >



              <h1
                className="
                text-6xl
                font-bold
                tracking-tight
                "
              >

                Welcome,

                <span
                  className="
                  ml-3
                  text-cyan-400
                  "
                >

                  {
                    profile?.customer?.username ||
                    "Customer"
                  }

                </span>


              </h1>





              <p
                className="
                mt-6
                max-w-xl
                text-lg
                text-slate-300
                "
              >

                Secure access to your banking
                profile, accounts, cards and
                transactions.

              </p>








              <div
                className="
                mt-8
                flex
                flex-wrap
                gap-4
                "
              >



                <Link

                  to="/customer/accounts"

                  className="
                  rounded-xl
                  bg-cyan-500
                  px-6
                  py-3
                  font-semibold
                  text-black
                  transition
                  hover:scale-105
                  hover:bg-cyan-400
                  "

                >

                  Open Accounts

                </Link>





                <Link

                  to="/customer/cards"

                  className="
                  rounded-xl
                  border
                  border-white/30
                  bg-white/10
                  px-6
                  py-3
                  font-semibold
                  backdrop-blur-md
                  transition
                  hover:scale-105
                  "

                >

                  Manage Cards

                </Link>





                <Link

                  to="/customer/transactions"

                  className="
                  rounded-xl
                  border
                  border-white/30
                  bg-white/10
                  px-6
                  py-3
                  font-semibold
                  backdrop-blur-md
                  transition
                  hover:scale-105
                  "

                >

                  Transactions

                </Link>



              </div>







            </div>













            {/* RIGHT SIDE CARDS */}


            <div
              className="
              grid
              gap-5
              "
            >





              {
                error && (

                  <div
                    className="
                    rounded-xl
                    bg-red-500/20
                    p-4
                    backdrop-blur-md
                    "
                  >

                    {error}

                  </div>

                )
              }









              {/* CARD 1 */}


              <div
                className="
                rounded-3xl
                border
                border-white/20
                bg-white/10
                p-6
                backdrop-blur-xl
                transition
                hover:-translate-y-2
                hover:bg-white/20
                "
              >


                <p
                  className="
                  text-sm
                  text-slate-300
                  "
                >

                  Username

                </p>



                <h2
                  className="
                  mt-3
                  text-3xl
                  font-bold
                  "
                >

                  {
                    profile?.customer?.username ||
                    "Loading..."
                  }

                </h2>


              </div>









              {/* CARD 2 */}


              <div
                className="
                rounded-3xl
                border
                border-white/20
                bg-white/10
                p-6
                backdrop-blur-xl
                transition
                hover:-translate-y-2
                hover:bg-white/20
                "
              >


                <p
                  className="
                  text-sm
                  text-slate-300
                  "
                >

                  Email

                </p>



                <h2
                  className="
                  mt-3
                  break-all
                  text-xl
                  font-semibold
                  "
                >

                  {
                    profile?.customer?.email ||
                    "Loading..."
                  }

                </h2>


              </div>









              {/* CARD 3 */}


              <div
                className="
                rounded-3xl
                border
                border-cyan-400/30
                bg-cyan-500/20
                p-6
                backdrop-blur-xl
                transition
                hover:-translate-y-2
                "
              >


                <p
                  className="
                  text-sm
                  text-cyan-200
                  "
                >

                  Account Balance

                </p>



                <h2
                  className="
                  mt-3
                  text-4xl
                  font-bold
                  "
                >


                  {

                    profile?.customer?.balance !== undefined

                    ?

                    `LKR ${
                      Number(
                        profile.customer.balance
                      )
                      .toLocaleString(
                        "en-US",
                        {
                          minimumFractionDigits:2
                        }
                      )
                    }`

                    :

                    "Loading..."

                  }


                </h2>



              </div>







            </div>





          </div>




        </section>




      </div>






    </div>


  );


}



export default CustomerDashboard;