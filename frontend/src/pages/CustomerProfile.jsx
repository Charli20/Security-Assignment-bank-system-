import CustomerNavbar from "../components/CustomerNavbar";


function CustomerProfile() {


  const services = [

    {
      title: "Bank Accounts",
      description:
        "Create, manage, and view your checking and savings accounts securely.",
      icon: "🏦",
    },


    {
      title: "Transactions",
      description:
        "Deposit, withdraw, and transfer money with fast and secure banking services.",
      icon: "💳",
    },


    {
      title: "Security",
      description:
        "Your financial information is protected with secure banking technology.",
      icon: "🔐",
    },


    {
      title: "Customer Support",
      description:
        "Get assistance and support whenever you need help with your banking services.",
      icon: "📞",
    },

  ];





  return (

    <div className="
      min-h-screen
      bg-slate-950
      text-slate-100
      flex
      flex-col
    ">


      <CustomerNavbar />



      <div className="
        flex-1
        relative
        overflow-hidden
      ">


        <div className="
          absolute
          inset-0
          bg-gradient-to-br
          from-cyan-900/30
          via-slate-950
          to-black
        " />




        <div className="
          relative
          mx-auto
          max-w-6xl
          px-6
          py-10
        ">



          {/* PROFILE HEADER */}

          <div className="
            rounded-3xl
            border
            border-white/10
            bg-white/10
            backdrop-blur-xl
            p-8
            shadow-2xl
          ">


            <h1 className="
              text-3xl
              font-bold
            ">

              Customer Profile

            </h1>



            <p className="
              mt-3
              text-slate-400
            ">

              Welcome to your digital banking dashboard.
              Manage your banking services safely and easily.

            </p>


          </div>







          {/* SERVICE CARDS */}


          <div className="mt-10">


            <h2 className="
              text-2xl
              font-semibold
            ">

              Banking Services

            </h2>



            <div className="
              mt-6
              grid
              gap-6
              md:grid-cols-2
            ">



              {
                services.map((service,index)=>(


                  <div

                    key={index}

                    className="
                      rounded-3xl
                      border
                      border-white/10
                      bg-white/10
                      backdrop-blur-xl
                      p-8
                      shadow-xl
                      transition
                      hover:-translate-y-2
                      hover:border-cyan-400/40
                    "

                  >


                    <div className="
                      text-5xl
                    ">

                      {service.icon}

                    </div>



                    <h3 className="
                      mt-5
                      text-xl
                      font-semibold
                    ">

                      {service.title}

                    </h3>



                    <p className="
                      mt-3
                      text-slate-400
                      leading-6
                    ">

                      {service.description}

                    </p>


                  </div>


                ))
              }



            </div>


          </div>



        </div>


      </div>







      {/* FOOTER */}


      <footer className="
        border-t
        border-white/10
        bg-slate-950/80
        backdrop-blur-xl
        py-8
        text-center
      ">


        <h2 className="
          text-xl
          font-semibold
          text-cyan-400
        ">

          Thank You

        </h2>



        <p className="
          mt-3
          text-slate-400
        ">

          Developed with dedication by

        </p>



        <div className="
          mt-3
          flex
          justify-center
          gap-4
          flex-wrap
        ">


          <span className="
            rounded-full
            bg-white/10
            px-5
            py-2
            text-cyan-300
          ">

            Chalidu

          </span>



          <span className="
            rounded-full
            bg-white/10
            px-5
            py-2
            text-cyan-300
          ">

            Sumudhu

          </span>



          <span className="
            rounded-full
            bg-white/10
            px-5
            py-2
            text-cyan-300
          ">

            Manjitha

          </span>


        </div>



        <p className="
          mt-5
          text-xs
          text-slate-500
        ">

          © {new Date().getFullYear()} Digital Banking System.
          Thank you for using our banking platform.

        </p>



      </footer>




    </div>

  );

}


export default CustomerProfile;