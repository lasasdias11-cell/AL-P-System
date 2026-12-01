import { initializeApp, getApps, getApp } from "https://www.gstatic.com/firebasejs/11.4.0/firebase-app.js";
import {
  getAuth,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  signOut,
  onAuthStateChanged,
  updateEmail,
  updatePassword,
  sendPasswordResetEmail,
  reauthenticateWithCredential,
  EmailAuthProvider,
  setPersistence,
  browserLocalPersistence,
  inMemoryPersistence
} from "https://www.gstatic.com/firebasejs/11.4.0/firebase-auth.js";
import {
  getFirestore,
  enableIndexedDbPersistence,
  collection,
  doc,
  addDoc,
  getDocs,
  getDoc,
  setDoc,
  updateDoc,
  deleteDoc,
  query,
  where,
  orderBy,
  onSnapshot,
  serverTimestamp,
  enableNetwork,
  disableNetwork,
  increment,
  runTransaction,
  writeBatch
} from "https://www.gstatic.com/firebasejs/11.4.0/firebase-firestore.js";

export const firebaseConfig = {
  apiKey: "AIzaSyCPl4RNDqJy8GFPR1Ixcs_maAhPKK_iIm0",
  authDomain: "al-p1-fb432.firebaseapp.com",
  projectId: "al-p1-fb432",
  storageBucket: "al-p1-fb432.firebasestorage.app",
  messagingSenderId: "627092911084",
  appId: "1:627092911084:web:80de6c0a270957842086c9"
};

let app;
let auth;
let db;
let isFirebaseInitialized = false;
let initError = null;
export let authPersistenceReady = Promise.resolve(false);

const AUTH_PERSISTENCE_TIMEOUT_MS = 5000;
const MEMORY_PERSISTENCE_TIMEOUT_MS = 2000;

async function enableOfflinePersistence(database) {
  try {
    await enableIndexedDbPersistence(database);
    console.info("[Firestore] Offline persistence enabled.");
  } catch (error) {
    if (error.code === "failed-precondition") {
      console.warn("[Firestore] Offline persistence is unavailable because another tab already owns the persistence lease.", error);
    } else if (error.code === "unimplemented") {
      console.warn("[Firestore] Offline persistence is not supported in this browser.", error);
    } else {
      console.error("[Firestore] Offline persistence setup failed:", error);
    }
  }
}

try {
  if (!getApps().length) {
    app = initializeApp(firebaseConfig);
  } else {
    app = getApp();
  }
  auth = getAuth(app);

  let persistenceTimeoutId;
  const localPersistencePromise = setPersistence(auth, browserLocalPersistence);
  const persistenceTimeoutPromise = new Promise((_, reject) => {
    persistenceTimeoutId = setTimeout(() => {
      reject(new Error(`Local auth persistence timed out after ${AUTH_PERSISTENCE_TIMEOUT_MS}ms.`));
    }, AUTH_PERSISTENCE_TIMEOUT_MS);
  });

  authPersistenceReady = Promise.race([localPersistencePromise, persistenceTimeoutPromise])
    .then(() => {
      console.log("[Firebase Auth] Local persistence successfully active.");
      return true;
    })
    .catch(async (persErr) => {
      console.error("[Firebase Auth] Local persistence setup failed:", persErr);
      try {
        let fallbackTimeoutId;
        const fallbackPromise = setPersistence(auth, inMemoryPersistence);
        const fallbackTimeoutPromise = new Promise((_, reject) => {
          fallbackTimeoutId = setTimeout(() => {
            reject(new Error(`In-memory auth persistence timed out after ${MEMORY_PERSISTENCE_TIMEOUT_MS}ms.`));
          }, MEMORY_PERSISTENCE_TIMEOUT_MS);
        });
        await Promise.race([fallbackPromise, fallbackTimeoutPromise])
          .finally(() => clearTimeout(fallbackTimeoutId));
        console.warn("[Firebase Auth] Falling back to in-memory persistence.");
      } catch (fallbackError) {
        console.error("[Firebase Auth] In-memory persistence setup failed:", fallbackError);
      }
      return false;
    })
    .finally(() => {
      clearTimeout(persistenceTimeoutId);
    });

  db = getFirestore(app);
  void enableOfflinePersistence(db);
  isFirebaseInitialized = true;
} catch (error) {
  console.error("[Firebase Init Error]:", error);
  initError = error;
}

export const secondaryApp = getApps().find(existingApp => existingApp.name === 'Secondary')
  || initializeApp(firebaseConfig, 'Secondary');
export const secondaryAuth = getAuth(secondaryApp);

export {
  initializeApp,
  getAuth,
  getFirestore,
  app,
  auth,
  db,
  isFirebaseInitialized,
  initError,

  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  signOut,
  onAuthStateChanged,
  updateEmail,
  updatePassword,
  sendPasswordResetEmail,
  reauthenticateWithCredential,
  EmailAuthProvider,
  setPersistence,
  browserLocalPersistence,
  inMemoryPersistence,

  collection,
  doc,
  addDoc,
  getDocs,
  getDoc,
  setDoc,
  updateDoc,
  deleteDoc,
  query,
  where,
  orderBy,
  onSnapshot,
  serverTimestamp,
  enableNetwork,
  disableNetwork,
  increment,
  runTransaction,
  writeBatch
};
