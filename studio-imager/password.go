package main

import (
	"errors"
	"strings"
)

// password.go: the password of the installation is also set in cs-team, so the same rules apply here (cs-team, auth.CheckPass).
// Without this check cs-team refuses it later, at the first start, and the random start password stays valid.
var weakPasswords = map[string]bool{
	"00000000": true, "11111111": true, "12345678": true, "123456789": true, "1234567890": true, "abcd1234": true,
	"abcdefgh": true, "admin123": true, "administrator": true, "changeme": true, "cs-team123": true, "csteam123": true,
	"iloveyou": true, "letmein1": true, "password": true, "password1": true, "passwort": true, "passwort1": true,
	"qwerty123": true, "qwertyui": true, "qwertzui": true, "schule123": true, "welcome1": true, "willkommen": true,
}

func checkPassword(p string) error {
	if len(p) < 8 {
		return errors.New(t("Passwort: bitte mindestens 8 Zeichen", "password: please use at least 8 characters"))
	}
	if len(p) > 72 {
		return errors.New(t("Passwort: bitte höchstens 72 Zeichen", "password: please use at most 72 characters"))
	}
	if strings.ContainsAny(p, "|\r\n") { // separator in the settings file of napp-it cs, its sign-in takes it out
		return errors.New(t("Passwort: das Zeichen | geht nicht", "password: the character | is not possible"))
	}
	l := strings.ToLower(p)
	if weakPasswords[l] || strings.Trim(l, string([]rune(l)[0])) == "" {
		return errors.New(t("Passwort: zu einfach (zum Beispiel 12345678, passwort oder lauter gleiche Zeichen)", "password: too common (for example 12345678, password or one repeated character)"))
	}
	return nil
}
