import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import ScrollTrigger from "gsap/ScrollTrigger";

import AdminNavbar from "../components/AdminNavbar";
import {
  getAdminUsers,
  updateAdminUser,
  deleteAdminUser,
} from "../services/adminService";

import backgroundVideo from "../assets/video1.mp4";

gsap.registerPlugin(ScrollTrigger);


function AdminUsers() {

  const usersRef = useRef([]);

  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(false);



  const loadUsers = async () => {
    try {
      setLoading(true);

      const response = await getAdminUsers();

      const data = Array.isArray(response.data)
        ? response.data
        : response.data?.users || [];

      setUsers(data);

    } catch (error) {
      console.error("Failed to load users:", error);
      setUsers([]);

    } finally {
      setLoading(false);
    }
  };



  useEffect(() => {
    loadUsers();
  }, []);




  useEffect(() => {

    gsap.fromTo(
      usersRef.current,
      { opacity: 0, y: 50, scale: 0.95 },
      {
        opacity: 1,
        y: 0,
        scale: 1,
        duration: 0.8,
        stagger: 0.15,
        ease: "power3.out",
        scrollTrigger: {
          trigger: usersRef.current[0],
          start: "top 80%",
        },
      }
    );

  }, [users]);





  const handleUpdate = async (user) => {

    try {

      const username = prompt(
        "Enter username:",
        user.username
      );

      const email = prompt(
        "Enter email:",
        user.email
      );

      const role = prompt(
        "Enter role:",
        user.role
      );


      if (
        username === null &&
        email === null &&
        role === null
      ) return;



      await updateAdminUser(user.id, {
        username,
        email,
        role,
      });


      alert("User updated successfully");

      loadUsers();

    } catch (error) {

      console.error(
        "Update user failed:",
        error
      );

      alert("Failed to update user");

    }

  };






  const handleDelete = async (id) => {

    const confirmDelete = window.confirm(
      "Are you sure you want to deactivate this user?"
    );


    if (!confirmDelete) return;


    try {

      await deleteAdminUser(id);

      alert(
        "User deactivated successfully"
      );

      loadUsers();


    } catch (error) {

      console.error(
        "Delete user failed:",
        error
      );

      alert(
        "Failed to delete user"
      );

    }

  };







  return (

<div className="relative min-h-screen overflow-hidden text-white">


<video
  autoPlay
  muted
  loop
  className="absolute inset-0 h-full w-full object-cover"
>
  <source src={backgroundVideo} type="video/mp4" />
</video>


<div className="absolute inset-0 bg-black/70" />



<div className="relative z-10">

<AdminNavbar />



<div className="mx-auto max-w-7xl px-6 py-12">


<div className="
rounded-3xl
border
border-white/10
bg-white/10
p-8
backdrop-blur-xl
shadow-2xl
">


<h1 className="text-4xl font-bold">
Admin Users
</h1>


<p className="mt-3 text-slate-300">
Review customers and manage user access.
</p>





{loading ? (

<p className="mt-8 text-slate-400">
Loading users...
</p>

) : users.length === 0 ? (

<p className="mt-8 text-slate-400">
No users available.
</p>

) : (


<div className="
mt-8
grid
gap-5
md:grid-cols-2
lg:grid-cols-3
">


{
users.map((user,index)=>(


<div
key={user.id || index}
ref={(el)=>usersRef.current[index]=el}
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


<div className="
flex
items-center
justify-between
"
>

<h2 className="
text-xl
font-semibold
">

{user.username || "Unknown User"}

</h2>


<span className="
rounded-full
bg-cyan-500/20
px-3
py-1
text-xs
text-cyan-300
">

{user.role || "customer"}

</span>


</div>



<p className="
mt-4
text-sm
text-slate-300
break-all
">

Email:
{" "}
{user.email || "N/A"}

</p>



<p className="
mt-2
text-sm
text-slate-400
">

User ID:
{" "}
{user.id}

</p>





<div className="
mt-6
flex
gap-3
">


<button

onClick={() => handleUpdate(user)}

className="
rounded-xl
bg-blue-600
px-4
py-2
text-sm
font-semibold
transition
hover:bg-blue-700
"

>

Update

</button>




<button

onClick={() => handleDelete(user.id)}

className="
rounded-xl
bg-red-600
px-4
py-2
text-sm
font-semibold
transition
hover:bg-red-700
"

>

Deactivate

</button>



</div>



</div>


))

}


</div>


)}



</div>


</div>


</div>


</div>

  );

}


export default AdminUsers;


// import { useEffect, useState } from "react";
// import AdminNavbar from "../components/AdminNavbar";
// import { getAdminUsers, updateAdminUser, deleteAdminUser } from "../services/adminService";

// function AdminUsers() {
//   const [users, setUsers] = useState([]);
//   const [loading, setLoading] = useState(false);

//   const loadUsers = async () => {
//     try {
//       setLoading(true);

//       const response = await getAdminUsers();

//       console.log("Admin users response:", response.data);

//       if (Array.isArray(response.data)) {
//         setUsers(response.data);
//       } else if (Array.isArray(response.data.users)) {
//         setUsers(response.data.users);
//       } else {
//         setUsers([]);
//       }

//     } catch (error) {
//       console.error("Failed to load users:", error);
//       setUsers([]);
//     } finally {
//       setLoading(false);
//     }
//   };


//   useEffect(() => {
//     loadUsers();
//   }, []);


//   const handleUpdate = async (user) => {
//     try {
//       const username = prompt(
//         "Enter username:",
//         user.username
//       );

//       const email = prompt(
//         "Enter email:",
//         user.email
//       );

//       const role = prompt(
//         "Enter role:",
//         user.role
//       );

//       if (
//         username === null &&
//         email === null &&
//         role === null
//       ) {
//         return;
//       }

//       await updateAdminUser(
//         user.id,
//         {
//           username,
//           email,
//           role
//         }
//       );

//       alert("User updated successfully");

//       loadUsers();

//     } catch (error) {
//       console.error("Update user failed:", error);
//       alert("Failed to update user");
//     }
//   };


//   const handleDelete = async (id) => {
//     const confirmDelete = window.confirm(
//       "Are you sure you want to deactivate this user?"
//     );

//     if (!confirmDelete) {
//       return;
//     }

//     try {
//       await deleteAdminUser(id);

//       alert("User deactivated successfully");

//       loadUsers();

//     } catch (error) {
//       console.error("Delete user failed:", error);
//       alert("Failed to delete user");
//     }
//   };


//   return (
//     <>
//       <AdminNavbar />

//       <div className="mx-auto max-w-6xl px-6 py-10">
//         <div className="rounded-2xl border border-slate-800 bg-slate-900/80 p-8 shadow-2xl">

//           <h1 className="text-2xl font-semibold">
//             Admin Users
//           </h1>

//           <p className="mt-2 text-slate-400">
//             Review customer accounts and manage account status.
//           </p>


//           {loading ? (
//             <p className="mt-6 text-slate-400">
//               Loading users...
//             </p>
//           ) : (

//             <div className="mt-6 space-y-3">

//               {users.length === 0 ? (

//                 <p className="text-slate-400">
//                   No users available.
//                 </p>

//               ) : (

//                 users.map((user, index) => (

//                   <div
//                     key={user.id || index}
//                     className="rounded-xl border border-slate-700 bg-slate-800 p-4"
//                   >

//                     <p className="font-semibold">
//                       {user.username || "Unknown User"}
//                     </p>

//                     <p className="text-sm text-slate-400">
//                       Email: {user.email || "N/A"}
//                     </p>

//                     <p className="text-sm text-slate-400">
//                       Role: {user.role || "customer"}
//                     </p>


//                     <div className="mt-4">

//                       <button
//                         onClick={() => handleUpdate(user)}
//                         className="rounded-lg bg-blue-600 px-4 py-2 text-white hover:bg-blue-700"
//                       >
//                         Update
//                       </button>


//                       <button
//                         onClick={() => handleDelete(user.id)}
//                         className="ml-3 rounded-lg bg-red-600 px-4 py-2 text-white hover:bg-red-700"
//                       >
//                         Deactivate
//                       </button>

//                     </div>

//                   </div>

//                 ))

//               )}

//             </div>

//           )}

//         </div>
//       </div>
//     </>
//   );
// }

// export default AdminUsers;

