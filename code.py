import React, { useState, useEffect } from 'react';
import { 
  MapPin, Users, Bike, Car, Bus, ChevronRight, Share2, 
  CheckCircle2, Clock, ShieldCheck, Phone, AlertCircle,
  Ticket, QrCode, ArrowRight, Home, UserCircle, 
  Moon, Sun, PhoneCall, HeartPulse, ShieldAlert,
  CreditCard, ChevronLeft, Info, Wifi, Signal, BatteryFull
} from 'lucide-react';

export default function App() {
  // --- CORE APP STATE ---
  const [activeTab, setActiveTab] = useState('home');
  const [simulatedHour, setSimulatedHour] = useState(new Date().getHours());
  const [showSOS, setShowSOS] = useState(false);

  // --- RIDE STATE ---
  const [rideStep, setRideStep] = useState('search'); 
  const [groupType, setGroupType] = useState('bike'); 
  const [groupSize, setGroupSize] = useState(1);
  const [findingProgress, setFindingProgress] = useState(0);
  const [friends, setFriends] = useState([
    { name: "You", status: "Host" },
    { name: "Priya", status: "Waiting..." },
    { name: "Kabir", status: "Waiting..." }
  ]);

  // --- SHUTTLE STATE ---
  const [shuttleStep, setShuttleStep] = useState('routes');
  const [selectedRoute, setSelectedRoute] = useState(null);
  const [selectedTime, setSelectedTime] = useState(null);
  const [passType, setPassType] = useState('single');

  // --- TIME LOGIC ---
  const isNight = simulatedHour >= 20 || simulatedHour < 5;
  const getGreeting = () => {
    if (simulatedHour >= 5 && simulatedHour < 12) return "Good Morning";
    if (simulatedHour >= 12 && simulatedHour < 17) return "Good Afternoon";
    if (simulatedHour >= 17 && simulatedHour < 20) return "Good Evening";
    return "Good Night";
  };
  const toggleDayNight = () => setSimulatedHour(isNight ? 14 : 23);

  // --- MOCK DATA ---
  const assignedBikes = [
    { id: 1, name: "Rahul K.", vehicle: "HR 26 DQ 1432", distance: "Arriving in 2 mins", otp: "4012" },
    { id: 2, name: "Vikash S.", vehicle: "HR 26 EQ 9981", distance: "Arriving in 3 mins", otp: "8821" },
    { id: 3, name: "Amit T.", vehicle: "DL 4S CS 1102", distance: "Arriving in 5 mins", otp: "1923" }
  ];

  const routes = [
    { id: 1, from: "Huda City Centre", to: "Cyber City", time: "35 mins", distance: "9 km", tags: ["High Demand", "AC"] },
    { id: 2, from: "Sector 56", to: "Udyog Vihar", time: "45 mins", distance: "14 km", tags: ["AC", "Wi-Fi"] }
  ];

  // --- SIMULATION LOGIC ---
  useEffect(() => {
    if (activeTab === 'ride' && rideStep === 'finding') {
      const interval = setInterval(() => {
        setFindingProgress(prev => {
          if (prev >= 100) {
            clearInterval(interval);
            setRideStep('active');
            return 100;
          }
          return prev + 1.5;
        });
      }, 30);
      return () => clearInterval(interval);
    }
  }, [rideStep, activeTab]);

  const simulateFriendsJoining = () => {
    setTimeout(() => {
      setFriends(prev => [{...prev[0]}, { name: "Priya", status: "Joined" }, {...prev[2]}]);
    }, 1500);
  };

  // --- RENDERERS ---
  const renderHome = () => (
    <div className="animate-in fade-in space-y-5">
      <div className="flex justify-between items-start mb-2">
        <div>
          <h2 className="text-3xl font-extrabold text-gray-900 tracking-tight">{getGreeting()},<br/>Rohan!</h2>
          <p className="text-gray-500 flex items-center text-sm mt-2 font-medium">
            <MapPin size={14} className="mr-1 text-blue-600" /> DLF Phase 2, Gurugram
          </p>
        </div>
        <button onClick={toggleDayNight} className="p-3 bg-white rounded-full shadow-sm border border-gray-100 hover:bg-gray-50 transition" title="Toggle Day/Night">
          {isNight ? <Moon size={22} className="text-indigo-600 fill-current" /> : <Sun size={22} className="text-orange-500 fill-current" />}
        </button>
      </div>

      {isNight && (
        <div className="bg-gradient-to-br from-indigo-900 to-gray-900 rounded-3xl p-5 text-white shadow-lg animate-in slide-in-from-top-4 relative overflow-hidden border border-indigo-700">
          <div className="absolute -right-4 -top-4 opacity-10"><ShieldAlert size={100} /></div>
          <div className="relative z-10">
            <div className="flex items-center space-x-2 mb-3"><ShieldCheck className="text-green-400" size={20} /><h3 className="font-bold text-sm tracking-widest uppercase text-indigo-200">Night Safety Active</h3></div>
            <p className="text-sm text-gray-300 mb-4">You're traveling late. We are monitoring your route. Need help?</p>
            <div className="flex space-x-3">
              <button onClick={() => setShowSOS(true)} className="flex-1 bg-red-500 hover:bg-red-600 text-white py-2.5 rounded-xl text-sm font-bold flex items-center justify-center shadow-lg shadow-red-500/30 transition">
                <PhoneCall size={16} className="mr-2" /> SOS / Police
              </button>
            </div>
          </div>
        </div>
      )}

      <h3 className="font-bold text-lg text-gray-800 pt-2">Where to?</h3>
      <div className="space-y-4">
        <div onClick={() => { setActiveTab('ride'); setRideStep('search'); }} className="bg-gradient-to-br from-blue-600 to-indigo-700 rounded-3xl p-5 text-white shadow-lg cursor-pointer relative overflow-hidden active:scale-95 transition">
          <div className="absolute -right-4 -bottom-4 opacity-20"><Car size={140} /></div>
          <div className="relative z-10">
            <div className="bg-white/20 w-12 h-12 rounded-2xl flex items-center justify-center mb-4"><Users size={24} className="text-white" /></div>
            <h3 className="text-2xl font-bold mb-1">Book a Ride</h3>
            <p className="text-blue-100 text-sm mb-4">Solo rides or Multi-Vehicle groups.</p>
          </div>
        </div>
        <div onClick={() => { setActiveTab('shuttle'); setShuttleStep('routes'); }} className="bg-white rounded-3xl p-5 border border-gray-100 shadow-md cursor-pointer relative overflow-hidden active:scale-95 transition">
          <div className="absolute -right-8 -bottom-8 opacity-5"><Bus size={150} /></div>
          <div className="relative z-10">
            <div className="bg-orange-100 w-12 h-12 rounded-2xl flex items-center justify-center mb-4"><Bus size={24} className="text-orange-600" /></div>
            <h3 className="text-xl font-bold text-gray-900 mb-1">Ride Along Shuttle</h3>
            <p className="text-gray-500 text-sm mb-4">Guaranteed seats for daily commuters.</p>
          </div>
        </div>
      </div>
    </div>
  );

  const renderRideFlow = () => {
    const baseFare = groupType === 'bike' ? 60 : 240;
    const syncFee = groupType === 'bike' ? 5 : 15;

    return (
      <div className="space-y-4">
        {rideStep !== 'active' && rideStep !== 'finding' && (
          <div className="flex items-center space-x-3 mb-6 pt-2">
            <button onClick={() => rideStep === 'search' ? setActiveTab('home') : setRideStep(rideStep === 'group_select' ? 'vehicles' : 'search')} className="p-2 bg-white shadow-sm border border-gray-100 rounded-full">
              <ChevronLeft className="w-5 h-5" />
            </button>
            <h2 className="text-xl font-bold">Plan your ride</h2>
          </div>
        )}

        {rideStep === 'search' && (
          <div className="space-y-6 animate-in fade-in slide-in-from-right-4">
            <div className="bg-white rounded-2xl p-4 border border-gray-100 shadow-sm">
              <div className="flex items-center space-x-3 mb-4"><div className="w-3 h-3 rounded-full bg-green-500"></div><div className="flex-1 border-b border-gray-100 pb-2 text-gray-600">Cyber City, Gurugram</div></div>
              <div className="flex items-center space-x-3 relative"><div className="absolute left-[5px] top-[-24px] w-0.5 h-6 bg-gray-200"></div><div className="w-3 h-3 rounded-full bg-red-500"></div><div className="flex-1 text-gray-900 font-semibold">Ambience Mall, Gurugram</div></div>
            </div>
            <button onClick={() => setRideStep('vehicles')} className="w-full bg-gray-900 text-white font-bold py-4 rounded-xl shadow-lg">Search Vehicles</button>
          </div>
        )}

        {rideStep === 'vehicles' && (
          <div className="space-y-4 animate-in fade-in slide-in-from-right-4">
            <h3 className="font-bold text-gray-500 text-sm uppercase tracking-wider mb-2">The "Ride Along" Specials</h3>
            
            <div onClick={() => { setGroupType('bike'); setGroupSize(3); setRideStep('group_select'); }} className="bg-blue-50 border-2 border-blue-500 rounded-2xl p-4 flex items-center cursor-pointer relative overflow-hidden">
              <div className="bg-blue-100 p-3 rounded-full mr-4 text-blue-600"><Bike size={24} /></div>
              <div className="flex-1">
                <h3 className="font-bold text-lg text-blue-900">Group Bikes</h3>
                <p className="text-xs text-blue-700 font-medium">Book up to 3 bikes</p>
              </div>
              <div className="text-right"><p className="font-bold text-lg">₹60 <span className="text-xs font-normal opacity-70">/pp</span></p></div>
            </div>

            <div onClick={() => { setGroupType('cab'); setGroupSize(2); setRideStep('group_select'); }} className="bg-indigo-50 border-2 border-indigo-500 rounded-2xl p-4 flex items-center cursor-pointer relative overflow-hidden">
              <div className="bg-indigo-100 p-3 rounded-full mr-4 text-indigo-600"><Car size={24} /></div>
              <div className="flex-1">
                <h3 className="font-bold text-lg text-indigo-900">Group Cabs</h3>
                <p className="text-xs text-indigo-700 font-medium">Book 2 cabs</p>
              </div>
              <div className="text-right"><p className="font-bold text-lg">₹240 <span className="text-xs font-normal opacity-70">/cab</span></p></div>
            </div>

            <h3 className="font-bold text-gray-500 text-sm uppercase tracking-wider mt-6 mb-2">Standard Rides</h3>
            <div className="bg-white border border-gray-100 shadow-sm rounded-2xl p-4 flex items-center opacity-80">
              <div className="bg-gray-100 p-3 rounded-full mr-4"><Bike size={24} className="text-gray-700" /></div>
              <div className="flex-1"><h3 className="font-bold">Solo Bike</h3><p className="text-xs text-gray-500">2 min away</p></div>
              <div className="font-bold">₹60</div>
            </div>
          </div>
        )}

        {rideStep === 'group_select' && (
          <div className="space-y-6 animate-in fade-in slide-in-from-right-4">
            <div className={`p-6 rounded-3xl text-center border ${groupType === 'bike' ? 'bg-blue-50 border-blue-100' : 'bg-indigo-50 border-indigo-100'}`}>
              <h3 className={`font-semibold mb-5 ${groupType === 'bike' ? 'text-blue-900' : 'text-indigo-900'}`}>
                How many {groupType === 'bike' ? 'bikes' : 'cabs'} do you need?
              </h3>
              <div className="flex justify-center space-x-6">
                {(groupType === 'bike' ? [1, 2, 3] : [1, 2]).map(num => (
                  <button key={num} onClick={() => setGroupSize(num)} className={`w-14 h-14 rounded-full text-xl font-bold transition-all shadow-sm flex items-center justify-center ${groupSize === num ? (groupType === 'bike' ? 'bg-blue-600 text-white scale-110 shadow-blue-300' : 'bg-indigo-600 text-white scale-110 shadow-indigo-300') : 'bg-white text-gray-600 border border-gray-200'}`}>
                    {num}
                  </button>
                ))}
              </div>
            </div>
            
            <div className="bg-white p-4 rounded-2xl shadow-sm border border-gray-100 space-y-3">
              <div className="flex justify-between text-gray-500 text-sm">
                <span>Base Fare ({groupSize}x)</span><span>₹{groupSize * baseFare}</span>
              </div>
              {groupSize > 1 && (
                <div className="flex justify-between text-orange-600 text-sm font-medium">
                  <span>Group Sync Fee</span><span>+₹{groupSize * syncFee}</span>
                </div>
              )}
              <div className="flex justify-between font-bold text-xl border-t border-gray-100 pt-3 text-gray-900">
                <span>Total Pre-auth</span><span>₹{(groupSize * baseFare) + (groupSize > 1 ? groupSize * syncFee : 0)}</span>
              </div>
            </div>

            <button onClick={() => setRideStep('finding')} className={`w-full text-white font-bold py-4 rounded-xl shadow-lg flex justify-center items-center space-x-2 active:scale-95 ${groupType === 'bike' ? 'bg-blue-600' : 'bg-indigo-600'}`}>
              <span>Confirm & Pre-auth</span><ChevronRight size={20} />
            </button>
          </div>
        )}

        {rideStep === 'finding' && (
          <div className="flex flex-col items-center justify-center py-16 space-y-8 animate-in fade-in text-center px-4">
            <div className="relative w-32 h-32 flex items-center justify-center">
              <svg className="absolute w-full h-full transform -rotate-90"><circle cx="64" cy="64" r="60" stroke="#f3f4f6" strokeWidth="8" fill="none" /><circle cx="64" cy="64" r="60" stroke={groupType === 'bike' ? "#2563eb" : "#4f46e5"} strokeWidth="8" fill="none" strokeDasharray="377" strokeDashoffset={377 - (377 * findingProgress) / 100} /></svg>
              <Users size={40} className={`animate-pulse ${groupType === 'bike' ? 'text-blue-600' : 'text-indigo-600'}`} />
            </div>
            <div>
              <h2 className="text-xl font-bold mb-2">Syncing Vehicles</h2>
              <p className="text-gray-500 text-sm px-4">Staggering dispatch so all drivers arrive within a 5-minute window...</p>
            </div>
          </div>
        )}

        {rideStep === 'active' && (
          <div className="space-y-4 animate-in fade-in slide-in-from-bottom-4 pt-2">
            <div className={`bg-gradient-to-r rounded-2xl p-5 text-white shadow-lg relative ${groupType === 'bike' ? 'from-blue-600 to-blue-800' : 'from-indigo-600 to-purple-800'}`}>
              <div className="flex justify-between items-start">
                <div><h2 className="text-xl font-bold">Ride Along Ready</h2><p className="text-white/80 text-sm mt-0.5">{groupSize} vehicles en route.</p></div>
                <ShieldCheck size={32} className="text-green-300" />
              </div>
              <button onClick={simulateFriendsJoining} className="mt-4 w-full bg-white text-gray-900 font-bold py-3 rounded-xl flex justify-center items-center space-x-2 text-sm shadow-sm active:scale-95 transition">
                <Share2 size={16} /><span>Share links to Friends</span>
              </button>
            </div>
            
            <h3 className="font-bold text-gray-800 text-sm uppercase tracking-wide px-1 mt-2">Host Master View</h3>
            
            <div className="space-y-3">
              {(groupType === 'bike' ? assignedBikes : assignedBikes).slice(0, groupSize).map((rider, idx) => (
                <div key={rider.id} className="bg-white border border-gray-200 rounded-2xl p-3 shadow-sm relative overflow-hidden">
                  <div className={`absolute top-0 left-0 w-1.5 h-full ${friends[idx]?.status === 'Joined' ? 'bg-green-500' : 'bg-gray-300'}`}></div>
                  <div className="flex justify-between items-center pl-3">
                    <div className="flex items-center space-x-3">
                      <div className="w-10 h-10 bg-gray-50 rounded-full flex items-center justify-center">
                        {groupType === 'bike' ? <Bike size={18} className="text-gray-600"/> : <Car size={18} className="text-gray-600"/>}
                      </div>
                      <div>
                        <h4 className="font-bold text-sm text-gray-900">{rider.name}</h4>
                        <p className="text-[10px] text-gray-500">{rider.vehicle}</p>
                      </div>
                    </div>
                    <div className="text-right pr-2">
                      <span className="text-[10px] uppercase text-gray-500 font-bold block mb-0.5">OTP</span>
                      <span className="font-mono font-extrabold text-lg text-gray-900 bg-gray-100 px-2 py-0.5 rounded">{rider.otp}</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
            
            <button onClick={() => { setRideStep('search'); setActiveTab('home'); setGroupSize(1); }} className="w-full py-4 text-red-500 text-sm font-bold flex justify-center items-center">
              Cancel Group Session
            </button>
          </div>
        )}
      </div>
    );
  };

  const renderShuttleFlow = () => (
    <div className="space-y-4">
      {shuttleStep === 'routes' && (
        <div className="animate-in fade-in slide-in-from-right-4">
          <div className="flex items-center space-x-3 mb-6 pt-2">
           <button onClick={() => setActiveTab('home')} className="p-2 bg-white rounded-full shadow-sm border border-gray-100">
             <ChevronLeft className="w-5 h-5" />
           </button>
           <h2 className="text-xl font-bold">Commuter Shuttles</h2>
          </div>
          <div className="space-y-4">
            {routes.map((route) => (
              <div key={route.id} onClick={() => { setSelectedRoute(route); setShuttleStep('details'); }} className="bg-white p-4 rounded-2xl shadow-sm border border-gray-100 cursor-pointer active:scale-95 transition-transform">
                <div className="flex justify-between mb-3">
                  <div className="flex space-x-2">{route.tags.map(t => <span key={t} className="text-[10px] font-bold bg-orange-50 text-orange-600 px-2 py-1 rounded-md">{t}</span>)}</div>
                  <span className="text-xs font-semibold text-gray-500 flex items-center"><Clock size={12} className="mr-1" /> {route.time}</span>
                </div>
                <div className="flex items-stretch space-x-3">
                  <div className="flex flex-col items-center justify-center py-1"><div className="w-2 h-2 rounded-full bg-blue-500"></div><div className="w-0.5 h-6 bg-gray-200 my-1"></div><div className="w-2 h-2 rounded-full bg-red-500"></div></div>
                  <div className="flex-1 flex flex-col justify-between"><p className="font-bold text-gray-900 text-sm">{route.from}</p><p className="font-bold text-gray-900 text-sm">{route.to}</p></div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {shuttleStep === 'details' && selectedRoute && (
        <div className="animate-in fade-in slide-in-from-right-4 space-y-6 pt-2">
          <button onClick={() => setShuttleStep('routes')} className="text-gray-500 text-sm font-medium flex items-center mb-2"><ChevronLeft size={16} className="mr-1" /> Back to Routes</button>
          <div className="bg-white p-4 rounded-2xl shadow-sm border border-gray-100">
            <p className="font-bold text-gray-900 flex items-center text-sm">{selectedRoute.from} <ArrowRight size={14} className="mx-2 text-gray-400"/> {selectedRoute.to}</p>
          </div>
          <div>
            <h3 className="font-bold text-gray-800 mb-3 flex items-center text-sm uppercase tracking-wider"><Clock size={16} className="mr-2 text-orange-600" /> Morning Slot</h3>
            <div className="grid grid-cols-2 gap-3">
              {["08:30 AM", "09:00 AM", "09:30 AM", "10:00 AM"].map(t => (
                <button key={t} onClick={() => setSelectedTime(t)} className={`py-3 px-4 rounded-xl font-bold text-sm border-2 transition-all ${selectedTime === t ? 'bg-orange-50 border-orange-500 text-orange-700' : 'bg-white border-gray-100'}`}>{t}</button>
              ))}
            </div>
          </div>
          <button disabled={!selectedTime} onClick={() => setShuttleStep('pass')} className={`w-full py-4 rounded-xl font-bold text-white shadow-lg transition-transform active:scale-95 ${selectedTime ? 'bg-gray-900 hover:bg-black' : 'bg-gray-300'}`}>Reserve Seat</button>
        </div>
      )}

      {shuttleStep === 'pass' && selectedRoute && (
        <div className="animate-in fade-in slide-in-from-bottom-4 space-y-5 pt-8 text-center">
          <div className="w-16 h-16 bg-green-100 text-green-600 rounded-full flex items-center justify-center mx-auto mb-2"><CheckCircle2 size={32} /></div>
          <h2 className="text-2xl font-bold text-gray-900">Seat Reserved!</h2>
          
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden border border-gray-100 relative mt-6 text-left">
            <div className="p-5 bg-gray-900 text-white flex justify-between items-center">
              <div><span className="bg-white/20 px-2 py-1 rounded text-[10px] font-bold uppercase tracking-wider">Single Trip</span><h3 className="text-2xl font-bold mt-2">{selectedTime}</h3></div>
              <Bus size={32} className="opacity-50" />
            </div>
            <div className="p-6 flex flex-col items-center">
              <QrCode size={120} className="text-gray-800 mb-4" />
              <p className="text-xs text-gray-500 font-medium bg-gray-50 px-4 py-2 rounded-lg">Vehicle No: HR 55 AB 1234</p>
            </div>
          </div>
          <button onClick={() => { setShuttleStep('routes'); setActiveTab('home'); }} className="w-full py-4 text-gray-500 font-bold hover:text-gray-800">Return Home</button>
        </div>
      )}
    </div>
  );

  const renderAccount = () => (
    <div className="animate-in fade-in slide-in-from-right-4 space-y-6">
      <h2 className="text-2xl font-extrabold text-gray-900 mb-6 pt-2">My Profile</h2>
      <div className="bg-gradient-to-r from-gray-900 to-gray-800 rounded-2xl p-5 text-white shadow-lg">
        <div className="flex justify-between items-center mb-4">
          <div className="flex items-center space-x-2"><CreditCard size={18} className="text-gray-400"/><span className="text-sm font-medium text-gray-300">Ride Wallet</span></div>
          <span className="text-xs bg-white/20 px-2 py-1 rounded">Auto-Reload ON</span>
        </div>
        <h2 className="text-3xl font-bold">₹1,240.00</h2>
        <p className="text-xs text-gray-400 mt-2">Used for automatic pre-auth on Group Sessions.</p>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-200 flex items-center justify-center p-2 sm:p-6 font-sans text-gray-800">
      
      {/* SOS Modal */}
      {showSOS && (
        <div className="fixed inset-0 z-[100] flex items-center justify-center bg-black/60 backdrop-blur-sm px-4">
          <div className="w-full max-w-sm bg-white rounded-3xl p-6 shadow-2xl animate-in zoom-in-95">
            <div className="w-16 h-16 bg-red-100 rounded-full flex items-center justify-center mx-auto mb-4"><AlertCircle size={32} className="text-red-600" /></div>
            <h2 className="text-2xl font-bold text-center mb-1">Emergency Help</h2>
            <div className="space-y-3 mt-6">
              <button className="w-full bg-red-600 text-white font-bold py-4 rounded-xl flex items-center justify-center shadow-lg"><PhoneCall size={18} className="mr-3" /> Call Police (112)</button>
              <button onClick={() => setShowSOS(false)} className="w-full mt-4 py-3 text-gray-400 font-bold text-sm">Cancel</button>
            </div>
          </div>
        </div>
      )}

      {/* FIXED Device Wrapper - Simulates phone on desktop with correct scrolling space */}
      <div className="w-full max-w-[400px] h-[85vh] min-h-[600px] max-h-[850px] bg-[#f8fafc] rounded-[2.5rem] shadow-2xl overflow-hidden relative flex flex-col border-[8px] border-gray-900 ring-4 ring-gray-200">
        
        {/* Fake Phone Status Bar */}
        <div className="w-full pt-3 pb-2 px-6 flex justify-between items-center bg-[#f8fafc] z-50">
          <span className="text-xs font-bold tracking-wider text-gray-900">{new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
          <div className="flex space-x-2 text-gray-900">
            <Signal size={14} />
            <Wifi size={14} />
            <BatteryFull size={14} />
          </div>
        </div>

        {/* Nav / Content Area - Added pb-32 so it scrolls completely past the bottom nav */}
        <div className="flex-1 overflow-y-auto px-5 pt-2 pb-32 scrollbar-hide relative z-10 bg-[#f8fafc]">
          {activeTab === 'home' && renderHome()}
          {activeTab === 'ride' && renderRideFlow()}
          {activeTab === 'shuttle' && renderShuttleFlow()}
          {activeTab === 'account' && renderAccount()}
        </div>

        {/* Bottom Nav */}
        <div className="absolute bottom-0 left-0 w-full bg-white border-t border-gray-100 px-6 py-4 flex justify-around items-center z-50 rounded-b-[1.5rem] shadow-[0_-10px_20px_rgba(0,0,0,0.03)]">
          {[
            { id: 'home', icon: Home, label: 'Home' },
            { id: 'ride', icon: Car, label: 'Rides' },
            { id: 'shuttle', icon: Bus, label: 'Shuttles' },
            { id: 'account', icon: UserCircle, label: 'Account' }
          ].map((tab) => (
            <button 
              key={tab.id} 
              onClick={() => { setActiveTab(tab.id); if(tab.id === 'ride') setRideStep('search'); if(tab.id === 'shuttle') setShuttleStep('routes'); }} 
              className={`flex flex-col items-center space-y-1 transition-all duration-200 ${activeTab === tab.id ? 'text-gray-900 transform scale-110' : 'text-gray-400 hover:text-gray-600'}`}
            >
              <tab.icon size={24} className={activeTab === tab.id ? 'fill-current' : ''} />
              <span className={`text-[10px] font-bold ${activeTab === tab.id ? 'opacity-100' : 'opacity-0 h-0 overflow-hidden'}`}>{tab.label}</span>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}