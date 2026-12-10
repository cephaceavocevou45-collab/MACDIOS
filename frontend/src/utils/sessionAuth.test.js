import test from "node:test";
import assert from "node:assert/strict";
import { sessionExpireeConfirmee } from "./sessionAuth.js";

test("une coupure réseau ne marque pas la session comme expirée", () => {
  assert.equal(sessionExpireeConfirmee({ code: "ERR_NETWORK" }), false);
  assert.equal(sessionExpireeConfirmee({ response: { status: 503 } }), false);
  assert.equal(sessionExpireeConfirmee({ response: { status: 403 } }), false);
});

test("un refus 401 explicite marque la session comme expirée", () => {
  assert.equal(sessionExpireeConfirmee({ response: { status: 401 } }), true);
});
