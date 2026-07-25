import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import AdminNavbar from "../components/AdminNavbar";

import {
  getAdminFraudAlerts,
  createAdminFraudAlert,
  updateAdminFraudAlert,
  deleteAdminFraudAlert,
} from "../services/adminService";

import backgroundVideo from "../assets/video1.mp4";

gsap.registerPlugin(ScrollTrigger);



function AdminFraudAlerts() {

  const alertRefs = useRef([]);

  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(false);




  const loadAlerts = async () => {

    try {

      setLoading(true);

      const response = await getAdminFraudAlerts();

      const data =
        Array.isArray(response.data)
          ? response.data
          : response.data?.fraud_alerts ||
            response.data?.alerts ||
            [];

      setAlerts(data);


    } catch(error) {

      console.error(
        "Failed to load fraud alerts:",
        error
      );

      setAlerts([]);

    } finally {

      setLoading(false);

    }

  };





  useEffect(() => {
    loadAlerts();
  }, []);





  useEffect(() => {

    gsap.fromTo(

      alertRefs.current,

      {
        opacity:0,
        y:40,
        scale:0.95
      },

      {
        opacity:1,
        y:0,
        scale:1,
        duration:0.7,
        stagger:0.12,
        ease:"power3.out",

        scrollTrigger:{
          trigger:alertRefs.current[0],
          start:"top 80%"
        }

      }

    );


  },[alerts]);







  const handleCreate = async () => {

    try {


      const transaction_id = prompt(
        "Transaction ID:"
      );

      const risk_score = prompt(
        "Risk Score:"
      );

      const risk_level = prompt(
        "Risk Level:",
        "HIGH"
      );

      const reason = prompt(
        "Reason:"
      );

      const action_taken = prompt(
        "Action Taken:",
        "BLOCKED"
      );



      if(!transaction_id) return;



      await createAdminFraudAlert({

        transaction_id,

        risk_score:Number(risk_score),

        risk_level,

        reason,

        action_taken

      });



      alert(
        "Fraud alert created successfully"
      );


      loadAlerts();



    } catch(error) {

      console.error(
        "Create fraud alert failed:",
        error
      );

      alert(
        "Failed to create fraud alert"
      );

    }

  };







  const handleUpdate = async(alert) => {

    try {


      const risk_score = prompt(
        "Risk Score:",
        alert.risk_score
      );


      const risk_level = prompt(
        "Risk Level:",
        alert.risk_level
      );


      const action_taken = prompt(
        "Action Taken:",
        alert.action_taken
      );



      await updateAdminFraudAlert(

        alert.id,

        {

          risk_score:Number(risk_score),

          risk_level,

          action_taken

        }

      );



      alert(
        "Fraud alert updated"
      );


      loadAlerts();



    } catch(error) {


      console.error(
        "Update fraud alert failed:",
        error
      );


      alert(
        "Failed to update fraud alert"
      );

    }

  };








  const handleDelete = async(id)=>{


    const confirmDelete =
      window.confirm(
        "Delete this fraud alert?"
      );


    if(!confirmDelete) return;



    try {


      await deleteAdminFraudAlert(id);


      alert(
        "Fraud alert deleted"
      );


      loadAlerts();



    } catch(error) {


      console.error(
        "Delete fraud alert failed:",
        error
      );


      alert(
        "Failed to delete fraud alert"
      );

    }

  };







return (

<div className="
relative
min-h-screen
overflow-hidden
text-white
">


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



<div className="
absolute
inset-0
bg-black/70
"/>




<div className="
relative
z-10
">


<AdminNavbar />





<div className="
mx-auto
max-w-7xl
px-6
py-12
">



<div className="
rounded-3xl
border
border-white/10
bg-white/10
p-6
backdrop-blur-xl
shadow-2xl
">



<div className="
flex
items-center
justify-between
">


<div>

<h1 className="
text-3xl
font-bold
">

Fraud Alerts

</h1>


<p className="
mt-2
text-sm
text-slate-400
">

Monitor suspicious banking activities.

</p>

</div>





<button

onClick={handleCreate}

className="
rounded-lg
bg-green-600
px-4
py-2
text-sm
font-semibold
hover:bg-green-700
"

>

Create Alert

</button>


</div>








{
loading ? (

<p className="
mt-6
text-slate-400
">

Loading fraud alerts...

</p>


) : alerts.length === 0 ? (


<p className="
mt-6
text-slate-400
">

No fraud alerts available.

</p>


) : (




<div className="
mt-6
grid
gap-4
md:grid-cols-3
lg:grid-cols-4
">


{

alerts.map((alert,index)=>(


<div

key={alert.id || index}

ref={(el)=>
alertRefs.current[index]=el
}

className="
rounded-2xl
border
border-white/20
bg-white/10
p-4
backdrop-blur-xl
transition
hover:-translate-y-1
hover:bg-white/20
"

>



<div className="
flex
items-center
justify-between
">


<h2 className="
text-sm
font-semibold
">

Fraud Alert #{alert.id}

</h2>



<span className="
rounded-full
bg-red-500/20
px-2
py-1
text-[10px]
text-red-300
">

{alert.risk_level || "HIGH"}

</span>



</div>







<p className="
mt-3
text-xs
text-slate-300
">

Transaction:

{" "}

{alert.transaction_id || "N/A"}

</p>




<p className="
mt-2
text-xs
text-slate-400
">

Risk Score:

{" "}

{alert.risk_score ?? "N/A"}

</p>




<p className="
mt-2
text-xs
text-slate-400
">

Action:

{" "}

{alert.action_taken || "N/A"}

</p>





<p className="
mt-2
text-xs
text-slate-400
line-clamp-2
">

Reason:

{" "}

{alert.reason || "No reason"}

</p>







<div className="
mt-4
flex
gap-2
">


<button

onClick={() =>
handleUpdate(alert)
}

className="
rounded-lg
bg-blue-600
px-3
py-1.5
text-xs
font-semibold
hover:bg-blue-700
"

>

Update

</button>





<button

onClick={() =>
handleDelete(alert.id)
}

className="
rounded-lg
bg-red-600
px-3
py-1.5
text-xs
font-semibold
hover:bg-red-700
"

>

Delete

</button>


</div>





</div>


))


}


</div>


)


}





</div>


</div>


</div>


</div>


);

}


export default AdminFraudAlerts;

// import { useEffect, useState } from "react";
// import AdminNavbar from "../components/AdminNavbar";
// import {
//   getAdminFraudAlerts,
//   createAdminFraudAlert,
//   updateAdminFraudAlert,
//   deleteAdminFraudAlert
// } from "../services/adminService";


// function AdminFraudAlerts() {

//   const [alerts, setAlerts] = useState([]);
//   const [loading, setLoading] = useState(false);



//   const loadAlerts = async () => {

//     try {

//       setLoading(true);

//       const response = await getAdminFraudAlerts();

//       console.log(
//         "Admin fraud alerts response:",
//         response.data
//       );


//       if (Array.isArray(response.data)) {

//         setAlerts(response.data);

//       } else if (
//         Array.isArray(response.data.fraud_alerts)
//       ) {

//         setAlerts(
//           response.data.fraud_alerts
//         );

//       } else if (
//         Array.isArray(response.data.alerts)
//       ) {

//         setAlerts(
//           response.data.alerts
//         );

//       } else {

//         setAlerts([]);

//       }


//     } catch(error) {

//       console.error(
//         "Failed to load fraud alerts:",
//         error
//       );

//       setAlerts([]);

//     } finally {

//       setLoading(false);

//     }

//   };



//   useEffect(() => {

//     loadAlerts();

//   }, []);





//   // ===============================
//   // CREATE FRAUD ALERT
//   // ===============================

//   const handleCreate = async () => {

//     try {

//       const transaction_id = prompt(
//         "Transaction ID:"
//       );

//       const risk_score = prompt(
//         "Risk Score:"
//       );

//       const risk_level = prompt(
//         "Risk Level:",
//         "HIGH"
//       );

//       const reason = prompt(
//         "Reason:"
//       );

//       const action_taken = prompt(
//         "Action Taken:",
//         "BLOCKED"
//       );


//       if (!transaction_id) {

//         return;

//       }



//       await createAdminFraudAlert({

//         transaction_id,
//         risk_score: Number(risk_score),
//         risk_level,
//         reason,
//         action_taken

//       });



//       alert(
//         "Fraud alert created successfully"
//       );


//       loadAlerts();


//     } catch(error) {


//       console.error(
//         "Create fraud alert failed:",
//         error
//       );


//       alert(
//         "Failed to create fraud alert"
//       );

//     }

//   };





//   // ===============================
//   // UPDATE FRAUD ALERT
//   // ===============================

//   const handleUpdate = async(alert) => {

//     try {


//       const risk_score = prompt(
//         "Risk Score:",
//         alert.risk_score
//       );


//       const risk_level = prompt(
//         "Risk Level:",
//         alert.risk_level
//       );


//       const action_taken = prompt(
//         "Action Taken:",
//         alert.action_taken
//       );



//       await updateAdminFraudAlert(

//         alert.id,

//         {

//           risk_score:
//             Number(risk_score),

//           risk_level,

//           action_taken

//         }

//       );



//       alert(
//         "Fraud alert updated"
//       );


//       loadAlerts();


//     } catch(error) {


//       console.error(
//         "Update fraud alert failed:",
//         error
//       );


//       alert(
//         "Failed to update fraud alert"
//       );

//     }

//   };





//   // ===============================
//   // DELETE FRAUD ALERT
//   // ===============================

//   const handleDelete = async(id) => {


//     const confirmDelete =
//       window.confirm(
//         "Delete this fraud alert?"
//       );


//     if(!confirmDelete){

//       return;

//     }



//     try {


//       await deleteAdminFraudAlert(id);


//       alert(
//         "Fraud alert deleted"
//       );


//       loadAlerts();



//     } catch(error) {


//       console.error(
//         "Delete fraud alert failed:",
//         error
//       );


//       alert(
//         "Failed to delete fraud alert"
//       );

//     }


//   };





//   return (

//     <>

//       <AdminNavbar />


//       <div className="mx-auto max-w-6xl px-6 py-10">


//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">


//           <div className="flex justify-between items-center">


//             <div>

//               <h1 className="text-2xl font-semibold">
//                 Fraud Alerts
//               </h1>


//               <p className="mt-2 text-slate-400">
//                 Review and manage fraud-engine alerts.
//               </p>

//             </div>



//             <button

//               onClick={handleCreate}

//               className="rounded-lg bg-green-600 px-4 py-2 text-white hover:bg-green-700"

//             >

//               Create Alert

//             </button>


//           </div>





//           {
//             loading ? (

//               <p className="mt-6 text-slate-400">
//                 Loading fraud alerts...
//               </p>


//             ) : (


//               <div className="mt-6 space-y-3">


//                 {
//                   alerts.length === 0 ? (

//                     <p className="text-slate-400">
//                       No fraud alerts available.
//                     </p>


//                   ) : (


//                     alerts.map(
//                       (alert,index)=>(


//                         <div

//                           key={
//                             alert.id || index
//                           }

//                           className="rounded-xl border border-slate-700 bg-slate-800 p-4"

//                         >


//                           <p className="font-semibold">

//                             Fraud Alert #{alert.id}

//                           </p>



//                           <p className="text-sm text-slate-400">

//                             Transaction ID:
//                             {" "}
//                             {alert.transaction_id || "N/A"}

//                           </p>



//                           <p className="text-sm text-slate-400">

//                             Risk Score:
//                             {" "}
//                             {alert.risk_score ?? "N/A"}

//                           </p>



//                           <p className="text-sm text-slate-400">

//                             Risk Level:
//                             {" "}
//                             {alert.risk_level || "N/A"}

//                           </p>



//                           <p className="text-sm text-slate-400">

//                             Action:
//                             {" "}
//                             {alert.action_taken || "N/A"}

//                           </p>




//                           <div className="mt-4">


//                             <button

//                               onClick={() =>
//                                 handleUpdate(alert)
//                               }

//                               className="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"

//                             >

//                               Update

//                             </button>



//                             <button

//                               onClick={() =>
//                                 handleDelete(alert.id)
//                               }

//                               className="ml-3 rounded-lg bg-red-600 px-4 py-2 text-white hover:bg-red-700"

//                             >

//                               Delete

//                             </button>


//                           </div>



//                         </div>


//                       )

//                     )

//                   )

//                 }


//               </div>


//             )

//           }


//         </div>


//       </div>


//     </>

//   );

// }


// export default AdminFraudAlerts;
